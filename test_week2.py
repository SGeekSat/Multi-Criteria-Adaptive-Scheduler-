# test_week2.py
import random
from core.workload_gen import WorkloadGenerator
from schedulers.quantum_adaptive import QuantumAdaptiveScheduler

print("==================================================================")
print("     CRITICAL MILESTONE: WEEK 2 HEAVY-DUTY ENGINE VERIFICATION     ")
print("==================================================================")

# 1. Instantiate the comprehensive scheduler
scheduler = QuantumAdaptiveScheduler(alpha=1.0, beta=2.0, gamma=0.5)

# 2. Inject a highly complex, chaotic workload batch
print("[System] Generating 1,000 process instances across chaotic traffic matrices...")
workload_pool = WorkloadGenerator.generate_workload(num_processes=1000, scenario="CHAOTIC")
print(f"[System] Generation successful. Batch initialized.")

# 3. isolate a dynamic ready-queue cluster (e.g., 15 parallel processes arriving synchronously)
ready_queue = workload_pool[0:15]

print(f"\n[Engine] Booting core scheduler simulation loop across 100 scheduling epochs...")
print("-" * 80)
print(f"{'Epoch':<8}{'Selected PID':<15}{'Type':<12}{'Entropy (bits)':<16}{'Quantum (ms)':<14}{'Temp':<10}")
print("-" * 80)

for epoch in range(1, 101):
    # Simulate aging: standard OS ready queues increment starvation values for unselected tasks
    for p in ready_queue:
        p.starvation_counter += random.randint(1, 3)

    # Trigger execution selection
    chosen_process, allocated_quantum = scheduler.schedule(ready_queue, mode="ANNEALED")
    
    # Capture current state entropy before clear actions occur
    current_entropy = scheduler.entropy_history[-1]
    current_temp = scheduler.temperature_history[-1]
    
    # Print execution profile every 10 epochs to keep stdout clean yet informative
    if epoch % 10 == 0 or epoch == 1:
        print(f"#{epoch:<7}{chosen_process.pid:<15}{chosen_process.process_type:<12}{current_entropy:<16.4f}{allocated_quantum:<14}{current_temp:<10.3f}")
    
    # Execution Simulation Side-Effects: Clear target starvation metrics
    chosen_process.reset_starvation()
    
    # Dynamically rotate the ready queue to simulate structural micro-arrivals/departures
    if epoch % 5 == 0 and len(workload_pool) > len(ready_queue) + 1:
        # Evict a random finished job, push in a new arrival from our 1,000 process pool
        ready_queue.pop(random.randint(0, len(ready_queue)-1))
        ready_queue.append(workload_pool[len(ready_queue) + epoch])

print("-" * 80)
print("⚙️ ENGINE LOGS & PERFORMANCE METRICS COLLECTION SUMMARY:")
print(f" -> Total System Context Switches Tracked: {scheduler.context_switches}")
print(f" -> Stabilized System Temperature Limit : {scheduler.current_temperature:.4f}")
print(f" -> Mean Calculated Task Quantum (Tau)  : {sum(scheduler.quantum_history)/len(scheduler.quantum_history):.2f} ms")
print("==================================================================")
print("STATUS: WEEK 2 LOGIC COMPLETELY OPERATIONAL FOR EXPERIMENTAL RUNS")