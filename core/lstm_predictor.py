"""
core/lstm_predictor.py

LSTM-Based Queue State Predictor.
Takes the last 20 ticks of [entropy, queue_size] as input and
predicts the queue size 10 ticks ahead, enabling the scheduler
to preemptively adapt before congestion hits.
"""

import numpy as np
import os
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset

MODEL_PATH = "lstm_predictor.pt"
SEQUENCE_LEN = 20     # how many past ticks to look at
PREDICT_AHEAD = 10    # how many ticks into the future to predict
INPUT_SIZE = 2        # [entropy, queue_size]
HIDDEN_SIZE = 48
NUM_LAYERS = 2
EPOCHS = 20
BATCH_SIZE = 64
LR = 0.001


# ------------------------------------------------------------------
# PYTORCH MODEL DEFINITION
# ------------------------------------------------------------------
class LSTMModel(nn.Module):
    def __init__(self, input_size=INPUT_SIZE, hidden_size=HIDDEN_SIZE,
                 num_layers=NUM_LAYERS):
        super().__init__()
        self.lstm = nn.LSTM(
            input_size, hidden_size, num_layers,
            batch_first=True, dropout=0.2
        )
        self.fc = nn.Sequential(
            nn.Linear(hidden_size, 32),
            nn.ReLU(),
            nn.Linear(32, 1)
        )

    def forward(self, x):
        out, _ = self.lstm(x)
        return self.fc(out[:, -1, :]).squeeze(-1)


# ------------------------------------------------------------------
# MAIN PREDICTOR CLASS
# ------------------------------------------------------------------
class LSTMQueuePredictor:
    def __init__(self):
        self.model = LSTMModel()
        self.is_trained = False
        self._live_buffer = []   # rolling window for live prediction
        self._scaler_max_q = 1.0  # for normalizing queue size

    # ------------------------------------------------------------------
    # TRAINING DATA GENERATION
    # ------------------------------------------------------------------
    def generate_training_data(self, num_simulations=400):
        import copy
        from core.workload_gen import WorkloadGenerator
        from core.math_engine import QuantumMathEngine

        all_sequences, all_targets = [], []
        scenarios = ["CHAOTIC", "CPU_HEAVY", "IO_BURST"]

        for sim_idx in range(num_simulations):
            scenario = scenarios[sim_idx % 3]
            workload = WorkloadGenerator.generate_workload(
                num_processes=np.random.randint(40, 80),
                scenario=scenario
            )

            entropy_trace, queue_trace = self._run_trace(
                workload, QuantumMathEngine
            )

            if len(queue_trace) < SEQUENCE_LEN + PREDICT_AHEAD + 5:
                continue

            # FIXED: stride=5 instead of stride=1
            # This reduces sequences by 5x without losing coverage
            for i in range(0, len(queue_trace) - SEQUENCE_LEN - PREDICT_AHEAD, 5):
                seq_e = entropy_trace[i: i + SEQUENCE_LEN]
                seq_q = queue_trace[i: i + SEQUENCE_LEN]
                target = queue_trace[i + SEQUENCE_LEN + PREDICT_AHEAD - 1]
                all_sequences.append(list(zip(seq_e, seq_q)))
                all_targets.append(target)

        return np.array(all_sequences, dtype=np.float32), \
               np.array(all_targets, dtype=np.float32)

    def _run_trace(self, workload, MathEngine):
        """Runs a FIFO simulation and returns entropy + queue traces."""
        import copy
        pool = copy.deepcopy(workload)
        ready_queue = []
        entropy_trace, queue_trace = [], []
        active = None
        quantum_left = 0
        current_tick = 0
        max_ticks = 2000

        while (pool or ready_queue or active) and current_tick < max_ticks:
            arrived = [p for p in pool if p.arrival_time == current_tick]
            for p in arrived:
                ready_queue.append(p)
                pool.remove(p)

            for p in ready_queue:
                p.waiting_time += 1
                p.starvation_counter += 1

            if ready_queue:
                MathEngine.calculate_process_weights(ready_queue)
                MathEngine.Normalize_probabilities(ready_queue)
                h = MathEngine.calculate_system_entropy(ready_queue)
            else:
                h = 0.0

            entropy_trace.append(h)
            queue_trace.append(len(ready_queue))

            if active is None or quantum_left <= 0:
                if active and active.remaining_time > 0:
                    ready_queue.append(active)
                if ready_queue:
                    active = ready_queue.pop(0)
                    quantum_left = 4
                else:
                    active = None

            if active:
                active.remaining_time -= 1
                quantum_left -= 1
                if active.remaining_time <= 0:
                    active = None
                    quantum_left = 0

            current_tick += 1

        return entropy_trace, queue_trace

    # ------------------------------------------------------------------
    # TRAINING
    # ------------------------------------------------------------------
    def train(self, num_simulations=150):
        print("[LSTMPredictor] Generating training data...")
        X, y = self.generate_training_data(num_simulations)

        if len(X) == 0:
            print("[LSTMPredictor] No training data generated.")
            return 0.0

        # Normalize queue sizes
        self._scaler_max_q = float(X[:, :, 1].max()) + 1.0
        X[:, :, 1] /= self._scaler_max_q
        y_norm = y / self._scaler_max_q

        split = int(0.85 * len(X))
        X_train = torch.tensor(X[:split])
        y_train = torch.tensor(y_norm[:split])
        X_val = torch.tensor(X[split:])
        y_val = torch.tensor(y_norm[split:])

        dataset = TensorDataset(X_train, y_train)
        loader = DataLoader(dataset, batch_size=BATCH_SIZE, shuffle=True)

        optimizer = torch.optim.Adam(self.model.parameters(), lr=LR)
        loss_fn = nn.MSELoss()

        print(f"[LSTMPredictor] Training on {len(X_train)} sequences...")
        for epoch in range(EPOCHS):
            self.model.train()
            epoch_loss = 0.0
            for xb, yb in loader:
                optimizer.zero_grad()
                pred = self.model(xb)
                loss = loss_fn(pred, yb)
                loss.backward()
                optimizer.step()
                epoch_loss += loss.item()

            if (epoch + 1) % 10 == 0:
                self.model.eval()
                with torch.no_grad():
                    val_pred = self.model(X_val)
                    val_loss = loss_fn(val_pred, y_val).item()
                avg_loss = epoch_loss / len(loader)
                print(f"  Epoch {epoch+1}/{EPOCHS} | "
                      f"Train Loss: {avg_loss:.4f} | Val Loss: {val_loss:.4f}")

        # Final MAE in original queue-size units
        self.model.eval()
        with torch.no_grad():
            val_pred = self.model(X_val).numpy() * self._scaler_max_q
            val_true = y_val.numpy() * self._scaler_max_q
            mae = float(np.mean(np.abs(val_pred - val_true)))

        print(f"\n[LSTMPredictor] Training complete. Val MAE: {mae:.2f} processes")
        self.is_trained = True
        self._save_model()
        return mae

    # ------------------------------------------------------------------
    # PERSISTENCE
    # ------------------------------------------------------------------
    def _save_model(self):
        torch.save({
            "model_state": self.model.state_dict(),
            "scaler_max_q": self._scaler_max_q
        }, MODEL_PATH)
        print(f"[LSTMPredictor] Model saved to {MODEL_PATH}")

    def load_model(self):
        if os.path.exists(MODEL_PATH):
            checkpoint = torch.load(MODEL_PATH, map_location="cpu")
            self.model.load_state_dict(checkpoint["model_state"])
            self._scaler_max_q = checkpoint["scaler_max_q"]
            self.model.eval()
            self.is_trained = True
            print("[LSTMPredictor] Pre-trained model loaded.")
            return True
        return False

    # ------------------------------------------------------------------
    # LIVE PREDICTION (called every tick from the scheduler/dashboard)
    # ------------------------------------------------------------------
    def push_tick(self, entropy, queue_size):
        """
        Push one tick's signals. Returns predicted queue size 10 ticks
        ahead (float) once buffer has enough history, else None.
        """
        self._live_buffer.append([entropy, queue_size])
        if len(self._live_buffer) > SEQUENCE_LEN:
            self._live_buffer.pop(0)

        if len(self._live_buffer) < SEQUENCE_LEN:
            return None

        return self._predict()

    def _predict(self):
        if not self.is_trained:
            return None

        seq = np.array(self._live_buffer, dtype=np.float32).copy()
        seq[:, 1] /= self._scaler_max_q   # normalize queue
        x = torch.tensor(seq).unsqueeze(0)  # (1, seq_len, 2)

        self.model.eval()
        with torch.no_grad():
            pred_norm = self.model(x).item()

        predicted_queue = max(0.0, pred_norm * self._scaler_max_q)
        return round(predicted_queue, 1)

    def reset_buffer(self):
        self._live_buffer = []


# ------------------------------------------------------------------
# STANDALONE TRAINING SCRIPT
# Run: python -m core.lstm_predictor
# ------------------------------------------------------------------
if __name__ == "__main__":
    predictor = LSTMQueuePredictor()
    predictor.train(num_simulations=400)