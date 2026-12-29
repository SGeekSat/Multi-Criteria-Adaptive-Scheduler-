"""
core/workload_classifier.py

Real-Time Workload Classifier using Random Forest.
Detects whether the current workload is CPU_HEAVY, IO_BURST, or CHAOTIC
from live system signals, then switches to the optimal parameter profile
for the detected workload type.
"""

import numpy as np
import pickle
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

# Label mapping
WORKLOAD_LABELS = {0: "CPU_HEAVY", 1: "IO_BURST", 2: "CHAOTIC"}
LABEL_TO_INT = {"CPU_HEAVY": 0, "IO_BURST": 1, "CHAOTIC": 2}

# Best alpha/beta/gamma profiles per workload — derived from benchmark results
OPTIMAL_PROFILES = {
    "CPU_HEAVY": (2.2, 1.0, 0.5),   # Lean SJF: drain long jobs fast
    "IO_BURST":  (0.8, 2.5, 0.6),   # Lean fairness: starvation floods quickly
    "CHAOTIC":   (1.2, 1.5, 0.8),   # Balanced: unpredictable mix
}

MODEL_PATH = "workload_classifier_model.pkl"


class WorkloadClassifier:
    def __init__(self):
        self.model = None
        self.is_trained = False
        # Rolling window of last N signal snapshots for live classification
        self._signal_buffer = []
        self._buffer_size = 15

    # ------------------------------------------------------------------
    # TRAINING DATA GENERATION
    # ------------------------------------------------------------------
    def generate_training_data(self, samples_per_class=300):
        """
        Runs mini-simulations to collect labelled feature vectors.
        Features per sample (averaged over a window of ticks):
          - mean_entropy
          - std_entropy
          - mean_queue_size
          - std_queue_size
          - mean_avg_burst        (avg remaining time in queue)
          - mean_avg_starvation   (avg starvation counter)
          - arrival_density       (processes per tick estimate)
        """
        import copy, math
        from core.workload_gen import WorkloadGenerator
        from core.math_engine import QuantumMathEngine

        X, y = [], []

        for scenario, label in LABEL_TO_INT.items():
            print(f"  Generating {samples_per_class} samples for {scenario}...")
            for _ in range(samples_per_class):
                workload = WorkloadGenerator.generate_workload(
                    num_processes=np.random.randint(30, 80),
                    scenario=scenario
                )
                features = self._extract_features_from_workload(
                    workload, QuantumMathEngine
                )
                if features is not None:
                    X.append(features)
                    y.append(label)

        return np.array(X), np.array(y)

    def _extract_features_from_workload(self, workload, MathEngine):
        """Runs a short simulation pass and extracts signal features."""
        import copy
        pool = copy.deepcopy(workload)
        ready_queue = []
        entropies, queue_sizes, avg_bursts, avg_starvations = [], [], [], []

        current_tick = 0
        active = None
        quantum_left = 0
        max_ticks = 200  # short window — enough to characterise the workload

        while (pool or ready_queue or active) and current_tick < max_ticks:
            # Arrivals
            arrived = [p for p in pool if p.arrival_time == current_tick]
            for p in arrived:
                ready_queue.append(p)
                pool.remove(p)

            # Update waiting
            for p in ready_queue:
                p.waiting_time += 1
                p.starvation_counter += 1

            # Record signals when queue is non-empty
            if ready_queue:
                MathEngine.calculate_process_weights(ready_queue)
                MathEngine.Normalize_probabilities(ready_queue)
                h = MathEngine.calculate_system_entropy(ready_queue)
                entropies.append(h)
                queue_sizes.append(len(ready_queue))
                avg_bursts.append(
                    np.mean([p.remaining_time for p in ready_queue])
                )
                avg_starvations.append(
                    np.mean([p.starvation_counter for p in ready_queue])
                )

            # Simple FIFO execution for data generation (not the real scheduler)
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

        if len(entropies) < 5:
            return None  # not enough data from this run

        # Compute arrival density from original workload
        if len(workload) > 1:
            total_span = workload[-1].arrival_time - workload[0].arrival_time + 1
            arrival_density = len(workload) / max(total_span, 1)
        else:
            arrival_density = 0.0

        return [
            np.mean(entropies),
            np.std(entropies),
            np.mean(queue_sizes),
            np.std(queue_sizes),
            np.mean(avg_bursts),
            np.mean(avg_starvations),
            arrival_density,
        ]

    # ------------------------------------------------------------------
    # TRAINING
    # ------------------------------------------------------------------
    def train(self, samples_per_class=300):
        """Generates data, trains Random Forest, prints accuracy report."""
        print("[WorkloadClassifier] Generating training data...")
        X, y = self.generate_training_data(samples_per_class)

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )

        self.model = RandomForestClassifier(
            n_estimators=150,
            max_depth=12,
            random_state=42,
            n_jobs=-1
        )
        self.model.fit(X_train, y_train)

        y_pred = self.model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)

        print(f"\n[WorkloadClassifier] Training complete.")
        print(f"  Accuracy : {acc*100:.2f}%")
        print(classification_report(
            y_test, y_pred,
            target_names=list(WORKLOAD_LABELS.values())
        ))

        self.is_trained = True
        self._save_model()
        return acc

    # ------------------------------------------------------------------
    # PERSISTENCE
    # ------------------------------------------------------------------
    def _save_model(self):
        with open(MODEL_PATH, "wb") as f:
            pickle.dump(self.model, f)
        print(f"[WorkloadClassifier] Model saved to {MODEL_PATH}")

    def load_model(self):
        if os.path.exists(MODEL_PATH):
            with open(MODEL_PATH, "rb") as f:
                self.model = pickle.load(f)
            self.is_trained = True
            print("[WorkloadClassifier] Pre-trained model loaded.")
            return True
        return False

    # ------------------------------------------------------------------
    # LIVE CLASSIFICATION (called every N ticks from the scheduler)
    # ------------------------------------------------------------------
    def push_signal(self, entropy, queue_size, avg_burst, avg_starvation,
                    arrival_density=0.05):
        """
        Push one tick's worth of signals into the rolling buffer.
        Returns (label_string, confidence) once buffer is full, else None.
        """
        self._signal_buffer.append(
            [entropy, avg_burst, avg_starvation, arrival_density]
        )
        if len(self._signal_buffer) > self._buffer_size:
            self._signal_buffer.pop(0)

        if len(self._signal_buffer) < self._buffer_size:
            return None, 0.0

        return self._classify_buffer(queue_size)

    def _classify_buffer(self, current_queue_size):
        if not self.is_trained:
            return "UNKNOWN", 0.0

        buf = np.array(self._signal_buffer)
        features = np.array([[
            np.mean(buf[:, 0]),          # mean entropy
            np.std(buf[:, 0]),           # std entropy
            current_queue_size,          # current queue size
            np.std(buf[:, 1]),           # std queue (approximated from burst variance)
            np.mean(buf[:, 1]),          # mean avg burst
            np.mean(buf[:, 2]),          # mean avg starvation
            np.mean(buf[:, 3]),          # arrival density
        ]])

        pred = self.model.predict(features)[0]
        proba = self.model.predict_proba(features)[0]
        confidence = float(np.max(proba))
        label = WORKLOAD_LABELS[pred]
        return label, confidence

    def get_optimal_profile(self, label):
        """Returns (alpha, beta, gamma) for the detected workload type."""
        return OPTIMAL_PROFILES.get(label, (1.2, 1.5, 0.8))

    def get_feature_importances(self):
        """Returns dict of feature name -> importance for SHAP / display."""
        if not self.is_trained:
            return {}
        names = [
            "Mean Entropy", "Std Entropy", "Queue Size", "Queue Std",
            "Avg Burst Time", "Avg Starvation", "Arrival Density"
        ]
        return dict(zip(names, self.model.feature_importances_))


# ------------------------------------------------------------------
# STANDALONE TRAINING SCRIPT
# Run: python -m core.workload_classifier
# ------------------------------------------------------------------
if __name__ == "__main__":
    clf = WorkloadClassifier()
    clf.train(samples_per_class=300)