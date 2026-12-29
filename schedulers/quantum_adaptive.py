# # import random
# # import math
# # from core.math_engine import QuantumMathEngine
# # import os
# # import json
# # import requests

# # class QuantumAdaptiveScheduler:
# #     def __init__(self, alpha=1.0, beta=1.8, gamma=0.6, base_temperature=10.0):
# #         """
# #         Advanced Quantum-Inspired Scheduler Engine
# #         Hyperparameters:
# #         - alpha: Weight modifier for Shortest Job First bias
# #         - beta: Weight modifier for Starvation mitigation (exponentially aggressive)
# #         - gamma: Weight modifier for Static Priorities
# #         """
# #         self.alpha = alpha
# #         self.beta = beta
# #         self.gamma = gamma
        
# #         # Annealing & Thermodynamic States
# #         self.base_temperature = base_temperature
# #         self.current_temperature = base_temperature
# #         self.epoch_cycles = 0
        
# #         # Historical Logging for Analytics (Crucial for Week 4 Visualizations)
# #         self.entropy_history = []
# #         self.temperature_history = []
# #         self.quantum_history = []
# #         self.context_switches = 0
# #         self.last_allocated_pid = None

# #     def calculate_dynamic_quantum(self, entropy):
# #         """
# #         Mathematical Mapping Function: Maps Shannon Entropy to a continuous,
# #         dynamic execution time-slice allocation (tau).
# #         Formula: tau = max(2, round(12 / (entropy + 1)))
# #         """
# #         # High entropy (chaos) forces rapid interleaving (small quantum)
# #         # Low entropy (stability) grants long execution streams (large quantum)
# #         tau = max(2, round(12 / (entropy + 1)))
# #         return int(tau)

# #     def apply_thermal_filter(self, probabilities, entropy):
# #         """
# #         Applies a Simulated Annealing Boltzmann-like transformation to the state probabilities.
# #         Modifies system exploration vs exploitation behavior dynamically.
# #         """
# #         # Update temperature relative to state chaos and epoch aging
# #         self.current_temperature = max(0.05, (entropy * self.base_temperature) * math.pow(0.995, self.epoch_cycles))
        
# #         # If temperature is minimal, fall back to default probabilities to preserve processing cycles
# #         if self.current_temperature < 0.1:
# #             return probabilities

# #         # Apply Boltzmann transformation: P_i' = exp(P_i / T) / Sum(exp(P_j / T))
# #         try:
# #             exp_probs = [math.exp(p / self.current_temperature) for p in probabilities]
# #             sum_exp = sum(exp_probs)
# #             return [ep / sum_exp for ep in exp_probs]
# #         except OverflowError:
# #             # Prevent floating-point overflow during highly dense calculations
# #             return probabilities

# #     def select_process_stochastic(self, ready_queue):
# #         """Variant 1: Pure Roulette-Wheel State Vector Collapse"""
# #         QuantumMathEngine.calculate_process_weights(ready_queue, self.alpha, self.beta, self.gamma)
# #         QuantumMathEngine.Normalize_probabilities(ready_queue)
        
# #         r = random.uniform(0, 1)
# #         cumulative = 0.0
# #         for p in ready_queue:
# #             cumulative += p.probability
# #             if r <= cumulative:
# #                 return p
# #         return ready_queue[-1]

# #     def select_process_annealed(self, ready_queue, entropy):
# #         """Variant 2: Advanced Thermally Filtered State Vector Collapse"""
# #         QuantumMathEngine.calculate_process_weights(ready_queue, self.alpha, self.beta, self.gamma)
# #         QuantumMathEngine.Normalize_probabilities(ready_queue)
        
# #         # Extract, transform through thermal layer, and re-bind
# #         raw_probs = [p.probability for p in ready_queue]
# #         filtered_probs = self.apply_thermal_filter(raw_probs, entropy)
        
# #         for i, p in enumerate(ready_queue):
# #             p.probability = filtered_probs[i]
            
# #         # Spin the collapsed vector wheel
# #         r = random.uniform(0, 1)
# #         cumulative = 0.0
# #         for p in ready_queue:
# #             cumulative += p.probability
# #             if r <= cumulative:
# #                 return p
# #         return ready_queue[-1]

# #     # def schedule(self, ready_queue, mode="ANNEALED"):
# #     #     """
# #     #     Master orchestration entry point for the scheduling frame tick.
# #     #     """
# #     #     if not ready_queue:
# #     #         return None, 4  # Default empty-state time quantum

# #     #     self.epoch_cycles += 1
        
# #     #     # 1. Gauge structural system entropy
# #     #     # Temporary evaluation using standard normalization
# #     #     QuantumMathEngine.calculate_process_weights(ready_queue, self.alpha, self.beta, self.gamma)
# #     #     QuantumMathEngine.Normalize_probabilities(ready_queue)
# #     #     entropy = QuantumMathEngine.calculate_system_entropy(ready_queue)
        
# #     #     # 2. Derive customized execution limits
# #     #     tau = self.calculate_dynamic_quantum(entropy)
        
# #     #     # 3. Route selection through chosen algorithmic variant
# #     #     if mode == "PURE_STOCHASTIC":
# #     #         selected_process = self.select_process_stochastic(ready_queue)
# #     #     elif mode == "ANNEALED":
# #     #         selected_process = self.select_process_annealed(ready_queue, entropy)
# #     #     else:
# #     #         # Deterministic Fallback: Emulate Highest Weight Selection (Low-temperature limit)
# #     #         selected_process = max(ready_queue, key=lambda x: x.weight)

# #     #     # 4. Context Switch Auditing
# #     #     if self.last_allocated_pid and self.last_allocated_pid != selected_process.pid:
# #     #         self.context_switches += 1
# #     #     self.last_allocated_pid = selected_process.pid

# #     #     # 5. Metric Caching for Week 4 Visualizer Modules
# #     #     self.entropy_history.append(entropy)
# #     #     self.temperature_history.append(self.current_temperature)
# #     #     self.quantum_history.append(tau)

# #     #     return selected_process, tau
# #     def schedule(self, ready_queue, mode="ANNEALED", automated_tuning=True):
# #         """
# #         Master entry point with an integrated Autonomous Tuning Engine.
# #         """
# #         if not ready_queue:
# #             return None, 4

# #         self.epoch_cycles += 1
        
# #         # ------------------------------------------------------------
# #         # 🤖 AUTONOMOUS TUNING ENGINE (No Manual Adjustment Needed)
# #         # ------------------------------------------------------------
# #         if automated_tuning:
# #             # 1. Evaluate current queue depth and max starvation
# #             queue_depth = len(ready_queue)
# #             max_starvation = max(p.starvation_counter for p in ready_queue) if ready_queue else 0
            
# #             # 2. Dynamic Heuristic Adaptation Rules
# #             if max_starvation > 25:
# #                 # Emergency Starvation Mode: Massively prioritize aging tasks
# #                 self.alpha = 0.8
# #                 self.beta = 2.5  # High starvation push
# #                 self.gamma = 0.5
# #             elif queue_depth > 15:
# #                 # High-Congestion Mode: Prioritize short tasks to drain the queue rapidly
# #                 self.alpha = 2.2  # High SJF focus
# #                 self.beta = 1.2
# #                 self.gamma = 0.4
# #             else:
# #                 # Balanced/Stable Mode: Default optimal conditions
# #                 self.alpha = 1.2
# #                 self.beta = 1.5
# #                 self.gamma = 0.8
        
# #         # ------------------------------------------------------------
# #         # Run standard selection logic with finalized alpha/beta/gamma
# #         # ------------------------------------------------------------
# #         QuantumMathEngine.calculate_process_weights(ready_queue, self.alpha, self.beta, self.gamma)
# #         QuantumMathEngine.Normalize_probabilities(ready_queue)
# #         entropy = QuantumMathEngine.calculate_system_entropy(ready_queue)
        
# #         tau = self.calculate_dynamic_quantum(entropy)
        
# #         if mode == "ANNEALED":
# #             selected_process = self.select_process_annealed(ready_queue, entropy)
# #         else:
# #             selected_process = self.select_process_stochastic(ready_queue)

# #         if self.last_allocated_pid and self.last_allocated_pid != selected_process.pid:
# #             self.context_switches += 1
# #         self.last_allocated_pid = selected_process.pid

# #         self.entropy_history.append(entropy)
# #         self.temperature_history.append(self.current_temperature)
# #         self.quantum_history.append(tau)

# #         # Trigger AI-backed analysis (uses GROQ inference endpoint)
# #         try:
# #             self.last_analysis = self.ai_analyze_selection(ready_queue, entropy, selected_process, tau)
# #         except Exception:
# #             self.last_analysis = None

# #         return selected_process, tau

# #         if self.last_allocated_pid and self.last_allocated_pid != selected_process.pid:
# #             self.context_switches += 1
# #         self.last_allocated_pid = selected_process.pid

# #         self.entropy_history.append(entropy)
# #         self.temperature_history.append(self.current_temperature)
# #         self.quantum_history.append(tau)

# #         # ❌ REMOVED THE SELF.AI_ANALYZE_SELECTION CALL FROM HERE 
# #         # It was hammering the API every single millisecond tick.
# #         self.last_analysis = None 

# #         return selected_process, tau

# # import random
# # import math
# # from core.math_engine import QuantumMathEngine
# # import os
# # import json
# # import requests

# # class QuantumAdaptiveScheduler:
# #     def __init__(self, alpha=1.0, beta=1.8, gamma=0.6, base_temperature=10.0):
# #         """
# #         Advanced Quantum-Inspired Scheduler Engine
# #         Hyperparameters:
# #         - alpha: Weight modifier for Shortest Job First bias
# #         - beta: Weight modifier for Starvation mitigation (exponentially aggressive)
# #         - gamma: Weight modifier for Static Priorities
# #         """
# #         self.alpha = alpha
# #         self.beta = beta
# #         self.gamma = gamma
        
# #         # Annealing & Thermodynamic States
# #         self.base_temperature = base_temperature
# #         self.current_temperature = base_temperature
# #         self.epoch_cycles = 0
        
# #         # Historical Logging for Analytics
# #         self.entropy_history = []
# #         self.temperature_history = []
# #         self.quantum_history = []
# #         self.context_switches = 0
# #         self.last_allocated_pid = None
# #         self.last_analysis = None

# #     def calculate_dynamic_quantum(self, entropy):
# #         """
# #         Mathematical Mapping Function: Maps Shannon Entropy to a continuous,
# #         dynamic execution time-slice allocation (tau).
# #         Formula: tau = max(2, round(12 / (entropy + 1)))
# #         """
# #         tau = max(2, round(12 / (entropy + 1)))
# #         return int(tau)

# #     def apply_thermal_filter(self, probabilities, entropy):
# #         """
# #         Applies a Simulated Annealing Boltzmann-like transformation to the state probabilities.
# #         Modifies system exploration vs exploitation behavior dynamically.
# #         """
# #         self.current_temperature = max(0.05, (entropy * self.base_temperature) * math.pow(0.995, self.epoch_cycles))
        
# #         if self.current_temperature < 0.1:
# #             return probabilities

# #         try:
# #             exp_probs = [math.exp(p / self.current_temperature) for p in probabilities]
# #             sum_exp = sum(exp_probs)
# #             return [ep / sum_exp for ep in exp_probs]
# #         except OverflowError:
# #             return probabilities

# #     def select_process_stochastic(self, ready_queue):
# #         """Variant 1: Pure Roulette-Wheel State Vector Collapse"""
# #         QuantumMathEngine.calculate_process_weights(ready_queue, self.alpha, self.beta, self.gamma)
# #         QuantumMathEngine.Normalize_probabilities(ready_queue)
        
# #         r = random.uniform(0, 1)
# #         cumulative = 0.0
# #         for p in ready_queue:
# #             cumulative += p.probability
# #             if r <= cumulative:
# #                 return p
# #         return ready_queue[-1]

# #     def select_process_annealed(self, ready_queue, entropy):
# #         """Variant 2: Advanced Thermally Filtered State Vector Collapse"""
# #         QuantumMathEngine.calculate_process_weights(ready_queue, self.alpha, self.beta, self.gamma)
# #         QuantumMathEngine.Normalize_probabilities(ready_queue)
        
# #         raw_probs = [p.probability for p in ready_queue]
# #         filtered_probs = self.apply_thermal_filter(raw_probs, entropy)
        
# #         for i, p in enumerate(ready_queue):
# #             p.probability = filtered_probs[i]
            
# #         r = random.uniform(0, 1)
# #         cumulative = 0.0
# #         for p in ready_queue:
# #             cumulative += p.probability
# #             if r <= cumulative:
# #                 return p
# #         return ready_queue[-1]

# #     def schedule(self, ready_queue, mode="ANNEALED", automated_tuning=False):
# #         """
# #         Master entry point with an integrated Autonomous Tuning Engine.
# #         """
# #         if not ready_queue:
# #             return None, 4

# #         self.epoch_cycles += 1
        
# #         # ------------------------------------------------------------
# #         # 🤖 AUTONOMOUS TUNING HEURISTIC OVERRIDES
# #         # ------------------------------------------------------------
# #         # Only override weights if automated_tuning parameter is explicitly true
# #         if automated_tuning:
# #             queue_depth = len(ready_queue)
# #             max_starvation = max(p.starvation_counter for p in ready_queue) if ready_queue else 0
            
# #             if max_starvation > 25:
# #                 self.alpha = 0.8
# #                 self.beta = 2.5  
# #                 self.gamma = 0.5
# #             elif queue_depth > 15:
# #                 self.alpha = 2.2  
# #                 self.beta = 1.2
# #                 self.gamma = 0.4
        
# #         # ------------------------------------------------------------
# #         # Run standard selection logic with finalized alpha/beta/gamma
# #         # ------------------------------------------------------------
# #         QuantumMathEngine.calculate_process_weights(ready_queue, self.alpha, self.beta, self.gamma)
# #         QuantumMathEngine.Normalize_probabilities(ready_queue)
# #         entropy = QuantumMathEngine.calculate_system_entropy(ready_queue)
        
# #         tau = self.calculate_dynamic_quantum(entropy)
        
# #         if mode == "ANNEALED":
# #             selected_process = self.select_process_annealed(ready_queue, entropy)
# #         else:
# #             selected_process = self.select_process_stochastic(ready_queue)

# #         # Track historical context switches safely BEFORE return statements
# #         if self.last_allocated_pid and self.last_allocated_pid != selected_process.pid:
# #             self.context_switches += 1
# #         self.last_allocated_pid = selected_process.pid

# #         # Metric Caching
# #         self.entropy_history.append(entropy)
# #         self.temperature_history.append(self.current_temperature)
# #         self.quantum_history.append(tau)
# #         self.last_analysis = None 

# #         return selected_process, tau

# import math
# from core.math_engine import QuantumMathEngine

# # Hard starvation ceiling: a process waiting this many ticks is force-scheduled
# # regardless of weight. This is the one guarantee SJF and plain weighted
# # schedulers cannot make: it bounds worst-case wait time deterministically.
# STARVATION_CEILING = 12


# class QuantumAdaptiveScheduler:
#     def __init__(self, alpha=1.0, beta=1.8, gamma=0.6, base_temperature=10.0):
#         """
#         Quantum-Inspired Adaptive Scheduler.

#         Selection is DETERMINISTIC: at every tick we pick the process with the
#         highest composite weight (SJF urgency + starvation pressure + priority).
#         Shannon entropy of the weight distribution is still computed every tick,
#         but purely as a diagnostic signal used to size the dynamic time quantum
#         (chaotic queues -> short quantum / fast interleaving; stable queues ->
#         long quantum / fewer context switches). It is no longer used to inject
#         randomness into *which* process gets picked.

#         Hyperparameters:
#         - alpha: weight on Shortest-Job-First urgency
#         - beta:  weight on starvation mitigation (superlinear in wait time)
#         - gamma: weight on static priority
#         """
#         self.alpha = alpha
#         self.beta = beta
#         self.gamma = gamma

#         self.base_temperature = base_temperature
#         self.current_temperature = base_temperature
#         self.epoch_cycles = 0

#         self.entropy_history = []
#         self.temperature_history = []
#         self.quantum_history = []
#         self.context_switches = 0
#         self.last_allocated_pid = None
#         self.last_analysis = None

#     def calculate_dynamic_quantum(self, entropy):
#         """
#         Maps Shannon entropy of the current weight distribution to a time
#         slice. High entropy (many competitive processes) -> short quantum,
#         fast interleaving. Low entropy (one dominant process) -> long
#         quantum, fewer context switches.
#         """
#         tau = max(3, round(8 / (entropy + 0.5)))
#         return int(tau)

#     def _autotune(self, ready_queue):
#         """
#         Adjusts alpha/beta/gamma based on live queue state. This actually
#         runs now (previously gated behind a flag main.py never set), so the
#         'adaptive' behavior is real and visible across a simulation rather
#         than fixed at whatever values were passed in at construction time.
#         """
#         queue_depth = len(ready_queue)
#         max_starvation = max(p.starvation_counter for p in ready_queue)

#         if max_starvation > STARVATION_CEILING - 5:
#             # Approaching the starvation ceiling: lean hard into fairness.
#             self.alpha, self.beta, self.gamma = 0.8, 2.5, 0.5
#         elif queue_depth > 15:
#             # Congested queue: drain it fast by favoring short jobs.
#             self.alpha, self.beta, self.gamma = 2.2, 1.2, 0.4
#         else:
#             # Stable conditions: balanced default.
#             self.alpha, self.beta, self.gamma = 1.2, 1.5, 0.8

#     def schedule(self, ready_queue, mode="ANNEALED", automated_tuning=True):
#         if not ready_queue:
#             return None, 4

#         self.epoch_cycles += 1

#         if automated_tuning:
#             self._autotune(ready_queue)

#         # Weights/probabilities are always computed (entropy needs them as a
#         # diagnostic signal even on ticks where the starvation guarantee
#         # overrides the actual selection below).
#         QuantumMathEngine.calculate_process_weights(ready_queue, self.alpha, self.beta, self.gamma)
#         QuantumMathEngine.Normalize_probabilities(ready_queue)
#         entropy = QuantumMathEngine.calculate_system_entropy(ready_queue)

#         # Hard fairness guarantee: never let a process starve past the ceiling,
#         # no matter what the weight formula says. This is a structural
#         # advantage SJF cannot offer.
#         starved = [p for p in ready_queue if p.starvation_counter >= STARVATION_CEILING]
#         if starved:
#             selected_process = max(starved, key=lambda x: x.starvation_counter)
#         else:
#             # Deterministic collapse: always take the highest-weight process.
#             selected_process = max(ready_queue, key=lambda x: x.weight)

#         self.current_temperature = max(0.05, (entropy * self.base_temperature) * math.pow(0.995, self.epoch_cycles))
#         tau = self.calculate_dynamic_quantum(entropy)

#         if self.last_allocated_pid and self.last_allocated_pid != selected_process.pid:
#             self.context_switches += 1
#         self.last_allocated_pid = selected_process.pid

#         self.entropy_history.append(entropy)
#         self.temperature_history.append(self.current_temperature)
#         self.quantum_history.append(tau)
#         self.last_analysis = None

#         return selected_process, tau


"""
schedulers/quantum_adaptive.py

Quantum-Inspired Adaptive CPU Scheduler — Extended Version.

New in this version:
  1. WorkloadClassifier integration — detects workload type live and
     switches to the benchmark-validated optimal parameter profile.
  2. LSTMQueuePredictor integration — feeds predicted future queue size
     into the autotuner so it can act before congestion hits.
  3. XAIEngine integration — logs every scheduling decision with full
     weight decomposition for the explainability dashboard tab.
"""

import math
from core.math_engine import QuantumMathEngine

STARVATION_CEILING = 12


class QuantumAdaptiveScheduler:
    def __init__(self, alpha=1.0, beta=1.8, gamma=0.6, base_temperature=10.0,
                 use_classifier=True, use_lstm=True, use_xai=True):
        """
        Parameters
        ----------
        use_classifier : bool
            Enable live workload classification and profile switching.
        use_lstm : bool
            Enable LSTM-based predictive queue adaptation.
        use_xai : bool
            Enable decision trace logging for the XAI dashboard.
        """
        self.alpha = alpha
        self.beta  = beta
        self.gamma = gamma

        self.base_temperature    = base_temperature
        self.current_temperature = base_temperature
        self.epoch_cycles        = 0

        self.entropy_history     = []
        self.temperature_history = []
        self.quantum_history     = []
        self.context_switches    = 0
        self.last_allocated_pid  = None

        # Extension flags
        self.use_classifier = use_classifier
        self.use_lstm       = use_lstm
        self.use_xai        = use_xai

        # Live classification state
        self.detected_workload  = "UNKNOWN"
        self.classifier_confidence = 0.0
        self.classification_history = []   # [(tick, label, confidence)]

        # Predicted queue size from LSTM
        self.predicted_queue_size = None
        self.prediction_history   = []    # [(tick, actual, predicted)]

        # Lazy-load extensions so the scheduler still works if models
        # haven't been trained yet
        self._classifier = None
        self._predictor  = None
        self._xai        = None

        self._init_extensions()

    # ------------------------------------------------------------------
    # INITIALISE EXTENSIONS (lazy, non-fatal)
    # ------------------------------------------------------------------
    def _init_extensions(self):
        if self.use_classifier:
            try:
                from core.workload_classifier import WorkloadClassifier
                clf = WorkloadClassifier()
                loaded = clf.load_model()
                if loaded:
                    self._classifier = clf
                    print("[QuantumAdaptive] Workload classifier loaded.")
                else:
                    print("[QuantumAdaptive] No trained classifier found — "
                          "run core/workload_classifier.py to train.")
            except Exception as e:
                print(f"[QuantumAdaptive] Classifier init failed: {e}")

        if self.use_lstm:
            try:
                from core.lstm_predictor import LSTMQueuePredictor
                pred = LSTMQueuePredictor()
                loaded = pred.load_model()
                if loaded:
                    self._predictor = pred
                    print("[QuantumAdaptive] LSTM predictor loaded.")
                else:
                    print("[QuantumAdaptive] No trained LSTM found — "
                          "run core/lstm_predictor.py to train.")
            except Exception as e:
                print(f"[QuantumAdaptive] LSTM init failed: {e}")

        if self.use_xai:
            try:
                from core.xai_engine import XAIEngine
                self._xai = XAIEngine()
                print("[QuantumAdaptive] XAI engine initialised.")
            except Exception as e:
                print(f"[QuantumAdaptive] XAI init failed: {e}")

    # ------------------------------------------------------------------
    # DYNAMIC QUANTUM SIZING
    # ------------------------------------------------------------------
    def calculate_dynamic_quantum(self, entropy):
        tau = max(3, round(8 / (entropy + 0.5)))
        return int(tau)

    # ------------------------------------------------------------------
    # AUTOTUNING — now also considers LSTM prediction
    # ------------------------------------------------------------------
    def _autotune(self, ready_queue):
        queue_depth    = len(ready_queue)
        max_starvation = max(p.starvation_counter for p in ready_queue)

        # If LSTM predicts congestion is coming, act preemptively
        predicted_depth = self.predicted_queue_size
        if predicted_depth is not None and predicted_depth > 20:
            # Preemptive drain: shift toward SJF before the flood hits
            self.alpha, self.beta, self.gamma = 2.0, 1.2, 0.4
            return

        if max_starvation > STARVATION_CEILING - 5:
            self.alpha, self.beta, self.gamma = 0.8, 2.5, 0.5
        elif queue_depth > 15:
            self.alpha, self.beta, self.gamma = 2.2, 1.2, 0.4
        else:
            self.alpha, self.beta, self.gamma = 1.2, 1.5, 0.8

        # If classifier has detected a workload type with high confidence,
        # blend toward the optimal profile for that type
        if (self._classifier is not None
                and self.detected_workload != "UNKNOWN"
                and self.classifier_confidence > 0.70):
            opt_a, opt_b, opt_g = self._classifier.get_optimal_profile(
                self.detected_workload
            )
            blend = 0.4   # 40% toward optimal profile, 60% rule-based
            self.alpha = (1 - blend) * self.alpha + blend * opt_a
            self.beta  = (1 - blend) * self.beta  + blend * opt_b
            self.gamma = (1 - blend) * self.gamma + blend * opt_g

    # ------------------------------------------------------------------
    # MAIN SCHEDULE METHOD
    # ------------------------------------------------------------------
    def schedule(self, ready_queue, mode="ANNEALED", automated_tuning=True,
                 current_tick=0):
        if not ready_queue:
            return None, 4

        self.epoch_cycles += 1

        # --- Compute weights + entropy (always needed) ----------------
        QuantumMathEngine.calculate_process_weights(
            ready_queue, self.alpha, self.beta, self.gamma
        )
        QuantumMathEngine.Normalize_probabilities(ready_queue)
        entropy = QuantumMathEngine.calculate_system_entropy(ready_queue)

        # --- LSTM: push tick signal -----------------------------------
        if self._predictor is not None:
            pred = self._predictor.push_tick(entropy, len(ready_queue))
            if pred is not None:
                self.predicted_queue_size = pred
                self.prediction_history.append(
                    (current_tick, len(ready_queue), pred)
                )

        # --- Classifier: push signal every tick ----------------------
        if self._classifier is not None:
            avg_burst = sum(p.remaining_time for p in ready_queue) / len(ready_queue)
            avg_starv = sum(p.starvation_counter for p in ready_queue) / len(ready_queue)
            label, conf = self._classifier.push_signal(
                entropy, len(ready_queue), avg_burst, avg_starv
            )
            if label is not None and label != "UNKNOWN":
                self.detected_workload     = label
                self.classifier_confidence = conf
                self.classification_history.append((current_tick, label, conf))

        # --- Autotuning -----------------------------------------------
        if automated_tuning:
            self._autotune(ready_queue)
            # Re-compute weights with updated params
            QuantumMathEngine.calculate_process_weights(
                ready_queue, self.alpha, self.beta, self.gamma
            )
            QuantumMathEngine.Normalize_probabilities(ready_queue)

        # --- Hard starvation ceiling ----------------------------------
        starvation_override = False
        starved = [p for p in ready_queue
                   if p.starvation_counter >= STARVATION_CEILING]
        if starved:
            selected_process    = max(starved, key=lambda x: x.starvation_counter)
            starvation_override = True
        else:
            selected_process = max(ready_queue, key=lambda x: x.weight)

        # --- Runner-up (for XAI margin logging) ----------------------
        runner_up_pid    = None
        runner_up_weight = None
        if len(ready_queue) > 1:
            others = [p for p in ready_queue if p.pid != selected_process.pid]
            if others:
                runner_up = max(others, key=lambda x: x.weight)
                runner_up_pid    = runner_up.pid
                runner_up_weight = runner_up.weight

        # --- Temperature + quantum -----------------------------------
        self.current_temperature = max(
            0.05,
            (entropy * self.base_temperature) * math.pow(0.995, self.epoch_cycles)
        )
        tau = self.calculate_dynamic_quantum(entropy)

        # --- Context switch tracking ---------------------------------
        if (self.last_allocated_pid
                and self.last_allocated_pid != selected_process.pid):
            self.context_switches += 1
        self.last_allocated_pid = selected_process.pid

        # --- History -------------------------------------------------
        self.entropy_history.append(entropy)
        self.temperature_history.append(self.current_temperature)
        self.quantum_history.append(tau)

        # --- XAI logging ---------------------------------------------
        if self._xai is not None:
            self._xai.log_decision(
                tick=current_tick,
                selected_pid=selected_process.pid,
                selected_process=selected_process,
                ready_queue=ready_queue,
                alpha=self.alpha,
                beta=self.beta,
                gamma=self.gamma,
                starvation_override=starvation_override,
                runner_up_pid=runner_up_pid,
                runner_up_weight=runner_up_weight,
                entropy=entropy,
                quantum=tau,
            )

        return selected_process, tau

    # ------------------------------------------------------------------
    # CONVENIENCE ACCESSORS FOR DASHBOARD
    # ------------------------------------------------------------------
    def get_xai_log(self):
        if self._xai is None:
            return None
        return self._xai.get_log_dataframe()

    def get_xai_summary(self):
        if self._xai is None:
            return {}
        return self._xai.get_summary_stats()

    def get_shap_values(self):
        if self._xai is None or self._classifier is None:
            return {}
        if not self._classifier.is_trained:
            return {}
        import numpy as np
        # Build a small sample from classification history signals
        try:
            fi = self._classifier.get_feature_importances()
            return fi
        except Exception:
            return {}

    def reset_xai(self):
        if self._xai is not None:
            self._xai.reset()