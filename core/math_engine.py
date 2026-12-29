import math

class QuantumMathEngine:
    @staticmethod
    def calculate_process_weights(ready_queue, alpha=1.0, beta=1.5, gamma=0.5):
        """
        Calculates the adaptive weight (w_i) for each process in the ready queue.
        w_i combines remaining burst time, starvation, and static priority.
        """
        for p in ready_queue:
            # Shortest Job factor (inverse of remaining time)
            sjf_factor = 1.0 / (p.remaining_time + 0.1)
            # Starvation mitigation factor (exponential scaling to prevent lockouts)
            starve_factor = math.pow(p.starvation_counter, 1.5)
            # Static Priority factor (Inverting priority so lower number = higher weight)
            priority_factor = 1.0 / p.priority
            # Linear combination to establish overall process weight
            p.weight = (alpha * sjf_factor) + (beta * starve_factor) + (gamma * priority_factor)

    @staticmethod
    def Normalize_probabilities(ready_queue):
        """Maps weights to a valid probability distribution across the state vector."""
        total_weight = sum(p.weight for p in ready_queue)
        
        if total_weight == 0:
            for p in ready_queue:
                p.probability = 1.0 / len(ready_queue)
            return

        for p in ready_queue:
            p.probability = p.weight / total_weight

    @staticmethod
    def calculate_system_entropy(ready_queue):
        """
        Computes the instantaneous Shannon Entropy H of the system state vector.
        H = -Sum( P_i * log2(P_i) )
        """
        if not ready_queue or len(ready_queue) <= 1:
            return 0.0
            
        entropy = 0.0
        for p in ready_queue:
            if p.probability > 0:
                entropy -= p.probability * math.log2(p.probability)
        return entropy