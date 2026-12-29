# # import copy
# # from core.workload_gen import WorkloadGenerator
# # from schedulers.traditional import RoundRobinScheduler, SJFScheduler
# # from schedulers.cfs_linux import SimplifiedCFSScheduler
# # from schedulers.quantum_adaptive import QuantumAdaptiveScheduler

# # def run_simulation_engine(scheduler_backend, workload_dataset, mode_name="RR"):
# #     """
# #     Simulates a continuous tick-by-tick hardware clock runner.
# #     """
# #     # Create a deep copy to ensure identical starting conditions for each test
# #     pool = copy.deepcopy(workload_dataset)
# #     ready_queue = []
# #     finished_processes = []
    
# #     current_tick = 0
# #     active_process = None
# #     quantum_left = 0
    
# #     # Run loop until all processes are fully generated and completely processed
# #     while pool or ready_queue or active_process:
        
# #         # 1. Check for incoming arrivals at this specific millisecond tick
# #         arrivals = [p for p in pool if p.arrival_time == current_tick]
# #         for p in arrivals:
# #             ready_queue.append(p)
# #             pool.remove(p)
            
# #         # 2. Accumulate starvation and waiting times for processes sitting in the queue
# #         for p in ready_queue:
# #             p.update_waiting_time(current_tick)
            
# #         # 3. Handle CPU allocation logic
# #         if active_process is None or quantum_left <= 0:
# #             if active_process and active_process.remaining_time > 0:
# #                 # Context-switch out: return unfinished process back to the ready queue
# #                 ready_queue.append(active_process)
                
# #             if ready_queue:
# #                 # Trigger specific scheduler selection logic
# #                 if mode_name == "QUANTUM_ANNEALED":
# #                     active_process, allocated_quantum = scheduler_backend.schedule(ready_queue, mode="ANNEALED", automated_tuning=True)
# #                 else:
# #                     active_process, allocated_quantum = scheduler_backend.select_process(ready_queue)
                    
# #                 ready_queue.remove(active_process)
# #                 active_process.reset_starvation()
# #                 quantum_left = allocated_quantum
# #                 if active_process.start_time is None:
# #                     active_process.start_time = current_tick
# #             else:
# #                 active_process = None

# #         # 4. Process execution tick
# #         if active_process:
# #             active_process.remaining_time -= 1
# #             quantum_left -= 1
            
# #             # Update virtual runtime tracking if running CFS mode
# #             if mode_name == "CFS":
# #                 active_process.vruntime += (1.0 * active_process.priority)
                
# #             # Check if process completed its workload
# #             if active_process.remaining_time <= 0:
# #                 active_process.completion_time = current_tick + 1
# #                 active_process.calculate_turnaround()
# #                 finished_processes.append(active_process)
# #                 active_process = None
# #                 quantum_left = 0

# #         current_tick += 1

# #     return finished_processes, scheduler_backend.context_switches

# # # --- EXECUTION TRIAL RUN ---
# # if __name__ == "__main__":
# #     print("==================================================================")
# #     print("       BOOTING MASTER MULTI-SCHEDULER BENCHMARK SUITE             ")
# #     print("==================================================================")
    
# #     # Generate 50 chaotic processes to serve as our standardized baseline benchmark
# #     shared_workload = WorkloadGenerator.generate_workload(num_processes=50, scenario="CHAOTIC")
# #     print(f"[Dataset] Standardized baseline established with {len(shared_workload)} unique tasks.\n")

# #     # Evaluate Schedulers
# #     results = {}
    
# #     # 1. Round Robin
# #     rr_jobs, rr_cs = run_simulation_engine(RoundRobinScheduler(), shared_workload, "RR")
# #     results["Round Robin"] = (sum(p.waiting_time for p in rr_jobs)/50, rr_cs)
    
# #     # 2. Shortest Job First
# #     sjf_jobs, sjf_cs = run_simulation_engine(SJFScheduler(), shared_workload, "SJF")
# #     results["Shortest Job First"] = (sum(p.waiting_time for p in sjf_jobs)/50, sjf_cs)
    
# #     # 3. Linux CFS
# #     cfs_jobs, cfs_cs = run_simulation_engine(SimplifiedCFSScheduler(), shared_workload, "CFS")
# #     results["Linux CFS"] = (sum(p.waiting_time for p in cfs_jobs)/50, cfs_cs)
    
# #     # 4. Your Quantum Adaptive Scheduler
# #     q_jobs, q_cs = run_simulation_engine(QuantumAdaptiveScheduler(), shared_workload, "QUANTUM_ANNEALED")
# #     results["Quantum Adaptive"] = (sum(p.waiting_time for p in q_jobs)/50, q_cs)

# #     # Display Benchmark Outcomes
# #     print(f"{'Scheduler Model':<25}{'Avg Waiting Time (ms)':<25}{'Total Context Switches':<20}")
# #     print("-" * 75)
# #     for name, (avg_wait, cs) in results.items():
# #         print(f"{name:<25}{avg_wait:<25.2f}{cs:<20}")
# #     print("==================================================================\n")
# # def run_simulation_engine_generator(scheduler_backend, workload_dataset, mode_name="RR"):
# #     """
# #     Real-Time Variant: Yields the system state at every clock tick 
# #     to drive real-time graphical UI rendering loops seamlessly.
# #     """
# #     pool = copy.deepcopy(workload_dataset)
# #     ready_queue = []
# #     finished_processes = []
    
# #     current_tick = 0
# #     active_process = None
# #     quantum_left = 0
    
# #     while pool or ready_queue or active_process:
# #         # Check for incoming arrivals
# #         arrivals = [p for p in pool if p.arrival_time == current_tick]
# #         for p in arrivals:
# #             ready_queue.append(p)
# #             pool.remove(p)
            
# #         for p in ready_queue:
# #             p.update_waiting_time(current_tick)
            
# #         if active_process is None or quantum_left <= 0:
# #             if active_process and active_process.remaining_time > 0:
# #                 ready_queue.append(active_process)
                
# #             if ready_queue:
# #                 if mode_name == "QUANTUM_ANNEALED":
# #                     active_process, allocated_quantum = scheduler_backend.schedule(ready_queue, mode="ANNEALED")
# #                     entropy = scheduler_backend.entropy_history[-1]
# #                     temp = scheduler_backend.temperature_history[-1]
# #                 else:
# #                     active_process, allocated_quantum = scheduler_backend.select_process(ready_queue)
# #                     # Traditional models do not evaluate entropy/temp natively; provide defaults
# #                     from core.math_engine import QuantumMathEngine
# #                     QuantumMathEngine.calculate_process_weights(ready_queue)
# #                     QuantumMathEngine.Normalize_probabilities(ready_queue)
# #                     entropy = QuantumMathEngine.calculate_system_entropy(ready_queue)
# #                     temp = 0.0
                    
# #                 ready_queue.remove(active_process)
# #                 active_process.reset_starvation()
# #                 quantum_left = allocated_quantum
# #                 if active_process.start_time is None:
# #                     active_process.start_time = current_tick
# #             else:
# #                 active_process = None
# #                 entropy = 0.0
# #                 temp = 0.0

# #         if active_process:
# #             active_process.remaining_time -= 1
# #             quantum_left -= 1
# #             if mode_name == "CFS":
# #                 active_process.vruntime += (1.0 * active_process.priority)
                
# #             if active_process.remaining_time <= 0:
# #                 active_process.completion_time = current_tick + 1
# #                 active_process.calculate_turnaround()
# #                 finished_processes.append(active_process)
# #                 active_process = None
# #                 quantum_left = 0

# #         # UI Payload: Yield a snapshot of the operational state of this tick
# #         yield {
# #             "tick": current_tick,
# #             "ready_queue_size": len(ready_queue),
# #             "active_job_id": active_process.pid if active_process else "IDLE",
# #             "active_job_type": active_process.process_type if active_process else "N/A",
# #             "entropy": entropy,
# #             "temperature": temp,
# #             "quantum": quantum_left if active_process else 0,
# #             "completed_count": len(finished_processes)
# #         }
        
# #         current_tick += 1

# import copy
# from core.workload_gen import WorkloadGenerator
# from schedulers.traditional import RoundRobinScheduler, SJFScheduler
# from schedulers.cfs_linux import SimplifiedCFSScheduler
# from schedulers.quantum_adaptive import QuantumAdaptiveScheduler

# def run_simulation_engine(scheduler_backend, workload_dataset, mode_name="RR"):
#     """
#     Simulates a continuous tick-by-tick hardware clock runner.
#     """
#     pool = copy.deepcopy(workload_dataset)
#     ready_queue = []
#     finished_processes = []
    
#     current_tick = 0
#     active_process = None
#     quantum_left = 0
    
#     while pool or ready_queue or active_process:
        
#         arrivals = [p for p in pool if p.arrival_time == current_tick]
#         for p in arrivals:
#             ready_queue.append(p)
#             pool.remove(p)
            
#         for p in ready_queue:
#             p.update_waiting_time(current_tick)
            
#         if active_process is None or quantum_left <= 0:
#             if active_process and active_process.remaining_time > 0:
#                 ready_queue.append(active_process)
                
#             if ready_queue:
#                 if mode_name == "QUANTUM_ANNEALED":
#                     # Pass current_tick so XAI logging has accurate tick numbers
#                     active_process, allocated_quantum = scheduler_backend.schedule(
#                         ready_queue, mode="ANNEALED", current_tick=current_tick
#                     )
#                 else:
#                     active_process, allocated_quantum = scheduler_backend.select_process(ready_queue)
                    
#                 ready_queue.remove(active_process)
#                 active_process.reset_starvation()
#                 quantum_left = allocated_quantum
#                 if active_process.start_time is None:
#                     active_process.start_time = current_tick
#             else:
#                 active_process = None

#         if active_process:
#             active_process.remaining_time -= 1
#             quantum_left -= 1
            
#             if mode_name == "CFS":
#                 active_process.vruntime += (1.0 * active_process.priority)
                
#             if active_process.remaining_time <= 0:
#                 active_process.completion_time = current_tick + 1
#                 active_process.calculate_turnaround()
#                 finished_processes.append(active_process)
#                 active_process = None
#                 quantum_left = 0

#         current_tick += 1

#     return finished_processes, scheduler_backend.context_switches

# # --- EXECUTION TRIAL RUN ---
# if __name__ == "__main__":
#     print("==================================================================")
#     print("       BOOTING MASTER MULTI-SCHEDULER BENCHMARK SUITE             ")
#     print("==================================================================")
    
#     shared_workload = WorkloadGenerator.generate_workload(num_processes=50, scenario="CHAOTIC")
#     print(f"[Dataset] Standardized baseline established with {len(shared_workload)} unique tasks.\n")

#     results = {}
    
#     rr_jobs, rr_cs = run_simulation_engine(RoundRobinScheduler(), shared_workload, "RR")
#     results["Round Robin"] = (sum(p.waiting_time for p in rr_jobs)/50, rr_cs)
    
#     sjf_jobs, sjf_cs = run_simulation_engine(SJFScheduler(), shared_workload, "SJF")
#     results["Shortest Job First"] = (sum(p.waiting_time for p in sjf_jobs)/50, sjf_cs)
    
#     cfs_jobs, cfs_cs = run_simulation_engine(SimplifiedCFSScheduler(), shared_workload, "CFS")
#     results["Linux CFS"] = (sum(p.waiting_time for p in cfs_jobs)/50, cfs_cs)
    
#     q_jobs, q_cs = run_simulation_engine(QuantumAdaptiveScheduler(), shared_workload, "QUANTUM_ANNEALED")
#     results["Quantum Adaptive"] = (sum(p.waiting_time for p in q_jobs)/50, q_cs)

#     print(f"{'Scheduler Model':<25}{'Avg Waiting Time (ms)':<25}{'Total Context Switches':<20}")
#     print("-" * 75)
#     for name, (avg_wait, cs) in results.items():
#         print(f"{name:<25}{avg_wait:<25.2f}{cs:<20}")
#     print("==================================================================\n")

# def run_simulation_engine_generator(scheduler_backend, workload_dataset, mode_name="RR"):
#     """
#     Real-Time Variant: Yields the system state at every clock tick
#     to drive real-time graphical UI rendering loops seamlessly.
#     """
#     pool = copy.deepcopy(workload_dataset)
#     ready_queue = []
#     finished_processes = []
    
#     current_tick = 0
#     active_process = None
#     quantum_left = 0
#     entropy = 0.0
#     temp = 0.0
    
#     while pool or ready_queue or active_process:
#         arrivals = [p for p in pool if p.arrival_time == current_tick]
#         for p in arrivals:
#             ready_queue.append(p)
#             pool.remove(p)
            
#         for p in ready_queue:
#             p.update_waiting_time(current_tick)
            
#         if active_process is None or quantum_left <= 0:
#             if active_process and active_process.remaining_time > 0:
#                 ready_queue.append(active_process)
                
#             if ready_queue:
#                 if mode_name == "QUANTUM_ANNEALED":
#                     # Pass current_tick for accurate XAI logging and ML signal timing
#                     active_process, allocated_quantum = scheduler_backend.schedule(
#                         ready_queue, mode="ANNEALED", current_tick=current_tick
#                     )
#                     entropy = scheduler_backend.entropy_history[-1]
#                     temp    = scheduler_backend.temperature_history[-1]
#                 else:
#                     active_process, allocated_quantum = scheduler_backend.select_process(ready_queue)
#                     from core.math_engine import QuantumMathEngine
#                     QuantumMathEngine.calculate_process_weights(ready_queue)
#                     QuantumMathEngine.Normalize_probabilities(ready_queue)
#                     entropy = QuantumMathEngine.calculate_system_entropy(ready_queue)
#                     temp = 0.0
                    
#                 ready_queue.remove(active_process)
#                 active_process.reset_starvation()
#                 quantum_left = allocated_quantum
#                 if active_process.start_time is None:
#                     active_process.start_time = current_tick
#             else:
#                 active_process = None
#                 entropy = 0.0
#                 temp    = 0.0

#         if active_process:
#             active_process.remaining_time -= 1
#             quantum_left -= 1
#             if mode_name == "CFS":
#                 active_process.vruntime += (1.0 * active_process.priority)
                
#             if active_process.remaining_time <= 0:
#                 active_process.completion_time = current_tick + 1
#                 active_process.calculate_turnaround()
#                 finished_processes.append(active_process)
#                 active_process = None
#                 quantum_left = 0

#         yield {
#             "tick": current_tick,
#             "ready_queue_size": len(ready_queue),
#             "active_job_id":   active_process.pid          if active_process else "IDLE",
#             "active_job_type": active_process.process_type if active_process else "N/A",
#             "entropy":    entropy,
#             "temperature": temp,
#             "quantum":    quantum_left if active_process else 0,
#             "completed_count": len(finished_processes),
#             # Live ML signals passed through yield for dashboard display
#             "detected_workload":      getattr(scheduler_backend, "detected_workload", "UNKNOWN"),
#             "classifier_confidence":  getattr(scheduler_backend, "classifier_confidence", 0.0),
#             "predicted_queue_size":   getattr(scheduler_backend, "predicted_queue_size", None),
#         }
        
#         current_tick += 1

import copy
from core.workload_gen import WorkloadGenerator
from schedulers.traditional import RoundRobinScheduler, SJFScheduler
from schedulers.cfs_linux import SimplifiedCFSScheduler
from schedulers.quantum_adaptive import QuantumAdaptiveScheduler

def run_simulation_engine(scheduler_backend, workload_dataset, mode_name="RR"):
    """
    Simulates a continuous tick-by-tick hardware clock runner.
    Returns finished processes, context switches, and CPU utilization rate.
    """
    pool = copy.deepcopy(workload_dataset)
    ready_queue = []
    finished_processes = []

    current_tick = 0
    active_process = None
    quantum_left = 0
    idle_ticks = 0
    busy_ticks = 0

    while pool or ready_queue or active_process:

        arrivals = [p for p in pool if p.arrival_time == current_tick]
        for p in arrivals:
            ready_queue.append(p)
            pool.remove(p)

        for p in ready_queue:
            p.update_waiting_time(current_tick)

        if active_process is None or quantum_left <= 0:
            if active_process and active_process.remaining_time > 0:
                ready_queue.append(active_process)

            if ready_queue:
                if mode_name == "QUANTUM_ANNEALED":
                    active_process, allocated_quantum = scheduler_backend.schedule(
                        ready_queue, mode="ANNEALED", current_tick=current_tick
                    )
                else:
                    active_process, allocated_quantum = scheduler_backend.select_process(ready_queue)

                ready_queue.remove(active_process)
                active_process.reset_starvation()
                quantum_left = allocated_quantum
                if active_process.start_time is None:
                    active_process.start_time = current_tick
            else:
                active_process = None

        if active_process:
            active_process.remaining_time -= 1
            quantum_left -= 1
            busy_ticks += 1

            if mode_name == "CFS":
                active_process.vruntime += (1.0 * active_process.priority)

            if active_process.remaining_time <= 0:
                active_process.completion_time = current_tick + 1
                active_process.calculate_turnaround()
                finished_processes.append(active_process)
                active_process = None
                quantum_left = 0
        else:
            idle_ticks += 1

        current_tick += 1

    total_ticks = busy_ticks + idle_ticks
    cpu_utilization = round((busy_ticks / total_ticks) * 100, 2) if total_ticks > 0 else 0.0

    return finished_processes, scheduler_backend.context_switches, cpu_utilization


if __name__ == "__main__":
    print("==================================================================")
    print("       BOOTING MASTER MULTI-SCHEDULER BENCHMARK SUITE             ")
    print("==================================================================")

    shared_workload = WorkloadGenerator.generate_workload(num_processes=50, scenario="CHAOTIC")
    print(f"[Dataset] Standardized baseline established with {len(shared_workload)} unique tasks.\n")

    results = {}

    rr_jobs, rr_cs, rr_util = run_simulation_engine(RoundRobinScheduler(), shared_workload, "RR")
    results["Round Robin"] = (sum(p.waiting_time for p in rr_jobs)/50, rr_cs, rr_util)

    sjf_jobs, sjf_cs, sjf_util = run_simulation_engine(SJFScheduler(), shared_workload, "SJF")
    results["Shortest Job First"] = (sum(p.waiting_time for p in sjf_jobs)/50, sjf_cs, sjf_util)

    cfs_jobs, cfs_cs, cfs_util = run_simulation_engine(SimplifiedCFSScheduler(), shared_workload, "CFS")
    results["Linux CFS"] = (sum(p.waiting_time for p in cfs_jobs)/50, cfs_cs, cfs_util)

    q_jobs, q_cs, q_util = run_simulation_engine(QuantumAdaptiveScheduler(), shared_workload, "QUANTUM_ANNEALED")
    results["Quantum Adaptive"] = (sum(p.waiting_time for p in q_jobs)/50, q_cs, q_util)

    print(f"{'Scheduler':<25}{'Avg Wait':<20}{'Ctx Switches':<20}{'CPU Util %':<15}")
    print("-" * 80)
    for name, (avg_wait, cs, util) in results.items():
        print(f"{name:<25}{avg_wait:<20.2f}{cs:<20}{util:<15}")
    print("==================================================================\n")


def run_simulation_engine_generator(scheduler_backend, workload_dataset, mode_name="RR"):
    """
    Real-Time Variant: Yields system state at every clock tick for UI rendering.
    """
    pool = copy.deepcopy(workload_dataset)
    ready_queue = []
    finished_processes = []

    current_tick = 0
    active_process = None
    quantum_left = 0
    entropy = 0.0
    temp = 0.0

    while pool or ready_queue or active_process:
        arrivals = [p for p in pool if p.arrival_time == current_tick]
        for p in arrivals:
            ready_queue.append(p)
            pool.remove(p)

        for p in ready_queue:
            p.update_waiting_time(current_tick)

        if active_process is None or quantum_left <= 0:
            if active_process and active_process.remaining_time > 0:
                ready_queue.append(active_process)

            if ready_queue:
                if mode_name == "QUANTUM_ANNEALED":
                    active_process, allocated_quantum = scheduler_backend.schedule(
                        ready_queue, mode="ANNEALED", current_tick=current_tick
                    )
                    entropy = scheduler_backend.entropy_history[-1]
                    temp    = scheduler_backend.temperature_history[-1]
                else:
                    active_process, allocated_quantum = scheduler_backend.select_process(ready_queue)
                    from core.math_engine import QuantumMathEngine
                    QuantumMathEngine.calculate_process_weights(ready_queue)
                    QuantumMathEngine.Normalize_probabilities(ready_queue)
                    entropy = QuantumMathEngine.calculate_system_entropy(ready_queue)
                    temp = 0.0

                ready_queue.remove(active_process)
                active_process.reset_starvation()
                quantum_left = allocated_quantum
                if active_process.start_time is None:
                    active_process.start_time = current_tick
            else:
                active_process = None
                entropy = 0.0
                temp    = 0.0

        if active_process:
            active_process.remaining_time -= 1
            quantum_left -= 1
            if mode_name == "CFS":
                active_process.vruntime += (1.0 * active_process.priority)

            if active_process.remaining_time <= 0:
                active_process.completion_time = current_tick + 1
                active_process.calculate_turnaround()
                finished_processes.append(active_process)
                active_process = None
                quantum_left = 0

        yield {
            "tick":               current_tick,
            "ready_queue_size":   len(ready_queue),
            "active_job_id":      active_process.pid          if active_process else "IDLE",
            "active_job_type":    active_process.process_type if active_process else "N/A",
            "entropy":            entropy,
            "temperature":        temp,
            "quantum":            quantum_left if active_process else 0,
            "completed_count":    len(finished_processes),
            "detected_workload":      getattr(scheduler_backend, "detected_workload", "UNKNOWN"),
            "classifier_confidence":  getattr(scheduler_backend, "classifier_confidence", 0.0),
            "predicted_queue_size":   getattr(scheduler_backend, "predicted_queue_size", None),
        }

        current_tick += 1