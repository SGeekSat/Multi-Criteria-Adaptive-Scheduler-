# test_week1.py
from core.workload_gen import WorkloadGenerator
from core.math_engine import QuantumMathEngine

print("=== Running Week 1 Verification ===")

# 1. Generate a chaotic workload
workload = WorkloadGenerator.generate_workload(num_processes=5, scenario="CHAOTIC")
print(f"Successfully generated {len(workload)} dynamic processes.")

# 2. Simulate a dummy ready queue where all these processes have arrived
ready_queue = workload.copy()

# Simulating some starvation for process #2 to test adaptive weight scaling
ready_queue[2].starvation_counter = 20 

# 3. Process through Math Engine
QuantumMathEngine.calculate_process_weights(ready_queue)
QuantumMathEngine.Normalize_probabilities(ready_queue)
system_entropy = QuantumMathEngine.calculate_system_entropy(ready_queue)

# 4. Print results
print("\n--- Instantaneous Ready Queue State Vector ---")
for p in ready_queue:
    print(f"PID: {p.pid} | Type: {p.process_type} | Weight: {p.weight:.4f} | Prob: {p.probability:.4f} | Starvation Tick: {p.starvation_counter}")

print(f"\nCalculated System Entropy (H): {system_entropy:.4f} bits")
print("===========================================")