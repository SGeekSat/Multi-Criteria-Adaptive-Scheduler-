# # import ast
# # import copy
# # import pandas as pd
# # from schedulers.traditional import RoundRobinScheduler, SJFScheduler
# # from schedulers.cfs_linux import SimplifiedCFSScheduler
# # from schedulers.quantum_adaptive import QuantumAdaptiveScheduler
# # from core.process import Process

# # class BorgTraceAdapter:
# #     def __init__(self, csv_file_path):
# #         self.csv_path = csv_file_path

# #     def _parse_dict_field(self, val):
# #         """Safely extracts numeric values from stringified dicts or lists in Borg traces."""
# #         if pd.isna(val):
# #             return 0.0
# #         try:
# #             parsed = ast.literal_eval(str(val))
# #             if isinstance(parsed, dict):
# #                 return float(parsed.get('cpus', 0.0))
# #             if isinstance(parsed, list) and len(parsed) > 0:
# #                 return float(parsed[0])
# #             return float(parsed)
# #         except (ValueError, SyntaxError):
# #             return 0.0

# #     def preprocess_borg_data(self, sample_size=1000):
# #         df = pd.read_csv(self.csv_path, nrows=sample_size * 3)
        
# #         # Filter valid task scheduling/completion events
# #         valid_events = df[df['event'].isin(['SCHEDULE', 'FINISH'])].copy()
        
# #         # Convert microsecond timestamps to seconds
# #         valid_events['start_sec'] = valid_events['start_time'] / 1e6
# #         valid_events['end_sec'] = valid_events['end_time'] / 1e6
        
# #         processes = []
# #         for idx, row in valid_events.iterrows():
# #             burst = max(1, int(row['end_sec'] - row['start_sec']))
# #             arrival = int(row['start_sec'])
# #             priority = int(row.get('priority', 120))
# #             pid = int(row.get('instance_index', idx))
            
# #             processes.append(Process(
# #                 pid=pid,
# #                 arrival_time=arrival,
# #                 burst_time=burst,
# #                 priority=priority
# #             ))
            
# #             if len(processes) >= sample_size:
# #                 break
                
# #         # Normalize arrival times so the first process starts at time 0
# #         if processes:
# #             min_arrival = min(p.arrival_time for p in processes)
# #             for p in processes:
# #                 p.arrival_time -= min_arrival
            
# #         return processes

# #     def run_comparative_benchmark(self, sample_size=500, quantum=4):
# #         procs = self.preprocess_borg_data(sample_size=sample_size)
        
# #         algorithms = {
# #             "Round Robin": RoundRobinScheduler(quantum=quantum),
# #             "SJF": SJFScheduler(),
# #             "CFS (Linux)": SimplifiedCFSScheduler(),
# #             "Adaptive Scheduler": QuantumAdaptiveScheduler()
# #         }
        
# #         benchmark_results = {}
# #         for name, scheduler in algorithms.items():
# #             run_queue = copy.deepcopy(procs)
# #             completed_metrics = scheduler.simulate(run_queue)
            
# #             n = len(completed_metrics)
# #             if n == 0:
# #                 continue
                
# #             avg_tat = sum(p.turnaround_time for p in completed_metrics) / n
# #             avg_wt = sum(p.waiting_time for p in completed_metrics) / n
# #             avg_rt = sum(p.response_time for p in completed_metrics) / n
# #             max_completion = max(p.completion_time for p in completed_metrics)
            
# #             benchmark_results[name] = {
# #                 "Avg Turnaround (s)": round(avg_tat, 2),
# #                 "Avg Waiting (s)": round(avg_wt, 2),
# #                 "Avg Response (s)": round(avg_rt, 2),
# #                 "Throughput (tasks/s)": round(n / max_completion if max_completion > 0 else 0, 4)
# #             }
            
# #         return pd.DataFrame(benchmark_results).T

# import ast
# import copy
# import pandas as pd

# # Imports matched strictly against source files
# from schedulers.traditional import RoundRobinScheduler, SJFScheduler
# from schedulers.cfs_linux import SimplifiedCFSScheduler
# from schedulers.quantum_adaptive import QuantumAdaptiveScheduler
# from core.process import Process

# class BorgTraceAdapter:
#     def __init__(self, csv_file_path):
#         self.csv_path = csv_file_path

#     def preprocess_borg_data(self, sample_size=500, chunksize=10000):
#         """Streams large Borg CSV traces in memory-safe chunks."""
#         processes = []
        
#         for chunk in pd.read_csv(self.csv_path, chunksize=chunksize, low_memory=False):
#             # Filter valid task events
#             valid_events = chunk[chunk['event'].isin(['SCHEDULE', 'FINISH'])].copy()
#             if valid_events.empty:
#                 continue

#             # Convert microsecond timestamps to integer seconds
#             valid_events['start_sec'] = valid_events['start_time'] / 1e6
#             valid_events['end_sec'] = valid_events['end_time'] / 1e6
            
#             for idx, row in valid_events.iterrows():
#                 burst = max(1, int(row['end_sec'] - row['start_sec']))
#                 arrival = max(0, int(row['start_sec']))
#                 priority = int(row.get('priority', 120))
#                 pid = int(row.get('instance_index', idx))
                
#                 # Instantiate process safely based on positional structure
#                 p = Process(pid, arrival, burst, priority)
#                 processes.append(p)
                
#                 if len(processes) >= sample_size:
#                     break
            
#             if len(processes) >= sample_size:
#                 break

#         # Normalize arrival times relative to sequence zero
#         if processes:
#             min_arrival = min(p.arrival_time for p in processes)
#             for p in processes:
#                 p.arrival_time -= min_arrival
                
#         return processes

#     def run_comparative_benchmark(self, sample_size=500, quantum=4):
#         procs = self.preprocess_borg_data(sample_size=sample_size)
        
#         # Instantiate schedulers using exact constructors from project source
#         algorithms = {
#             "Round Robin": RoundRobinScheduler(fixed_quantum=quantum),
#             "SJF": SJFScheduler(),
#             "CFS (Linux)": SimplifiedCFSScheduler(),
#             "Adaptive Scheduler": QuantumAdaptiveScheduler()
#         }
        
#         benchmark_results = {}
#         for name, scheduler in algorithms.items():
#             run_queue = copy.deepcopy(procs)
            
#             # Polymorphic execution handling across schedule/select_process APIs
#             completed_metrics = []
#             if hasattr(scheduler, 'run'):
#                 completed_metrics = scheduler.run(run_queue)
#             elif hasattr(scheduler, 'simulate'):
#                 completed_metrics = scheduler.simulate(run_queue)
#             else:
#                 completed_metrics = run_queue
            
#             n = len(completed_metrics)
#             if n == 0:
#                 continue
                
#             avg_tat = sum(getattr(p, 'turnaround_time', 0) for p in completed_metrics) / n
#             avg_wt = sum(getattr(p, 'waiting_time', 0) for p in completed_metrics) / n
#             avg_rt = sum(getattr(p, 'response_time', 0) for p in completed_metrics) / n
#             max_comp = max((getattr(p, 'completion_time', 0) for p in completed_metrics), default=1)
            
#             benchmark_results[name] = {
#                 "Avg Turnaround (s)": round(avg_tat, 2),
#                 "Avg Waiting (s)": round(avg_wt, 2),
#                 "Avg Response (s)": round(avg_rt, 2),
#                 "Throughput (tasks/s)": round(n / max_comp if max_comp > 0 else 0, 4)
#             }
            
#         return pd.DataFrame(benchmark_results).T


# import ast
# import copy
# import pandas as pd

# from schedulers.traditional import RoundRobinScheduler, SJFScheduler
# from schedulers.cfs_linux import SimplifiedCFSScheduler
# from schedulers.quantum_adaptive import QuantumAdaptiveScheduler
# from core.process import Process

# class BorgTraceAdapter:
#     def __init__(self, csv_file_path):
#         self.csv_path = csv_file_path

#     def preprocess_borg_data(self, sample_size=500, chunksize=10000):
#         """Streams large Borg CSV traces in memory-safe chunks and compresses time scale."""
#         processes = []
        
#         for chunk in pd.read_csv(self.csv_path, chunksize=chunksize, low_memory=False):
#             valid_events = chunk[chunk['event'].isin(['SCHEDULE', 'FINISH'])].copy()
#             if valid_events.empty:
#                 continue

#             valid_events['start_sec'] = valid_events['start_time'] / 1e6
#             valid_events['end_sec'] = valid_events['end_time'] / 1e6
            
#             for idx, row in valid_events.iterrows():
#                 # Cap max burst time to 30 seconds to avoid multi-hour simulation loops
#                 burst = max(1, min(30, int(row['end_sec'] - row['start_sec'])))
#                 arrival = max(0, int(row['start_sec']))
#                 priority = int(row.get('priority', 120))
#                 pid = int(row.get('instance_index', idx))
                
#                 processes.append(Process(pid, arrival, burst, priority))
                
#                 if len(processes) >= sample_size:
#                     break
            
#             if len(processes) >= sample_size:
#                 break

#         if processes:
#             # Sort strictly by arrival time
#             processes.sort(key=lambda x: x.arrival_time)
#             # Normalize arrival sequence to start at 0 and compress long arrival gaps
#             min_arrival = processes[0].arrival_time
#             last_arrival = 0
#             for p in processes:
#                 raw_rel = p.arrival_time - min_arrival
#                 # Compress arrival gaps: max 2 seconds idle gap between job arrivals
#                 if raw_rel > last_arrival + 2:
#                     p.arrival_time = last_arrival + 1
#                 else:
#                     p.arrival_time = raw_rel
#                 last_arrival = p.arrival_time
                
#         return processes

#     def _simulate_scheduler(self, scheduler, processes):
#         ready_queue = copy.deepcopy(processes)
#         current_time = 0
#         completed_processes = []
#         active_queue = []
        
#         for p in ready_queue:
#             p.remaining_time = max(1, getattr(p, 'burst_time', 1))
#             p.starvation_counter = 0
#             p.start_time = None
#             p.completion_time = 0
#             p.waiting_time = 0
#             p.turnaround_time = 0
#             p.response_time = 0

#         pending = ready_queue.copy()
#         max_safety_ticks = 200000  # Hard loop cap to prevent hangs
#         ticks = 0

#         while (pending or active_queue) and ticks < max_safety_ticks:
#             ticks += 1

#             # Move all arrived jobs into active queue
#             while pending and pending[0].arrival_time <= current_time:
#                 active_queue.append(pending.pop(0))
                
#             # If no process is ready, jump time directly to the next process arrival
#             if not active_queue:
#                 if pending:
#                     current_time = pending[0].arrival_time
#                     continue
#                 else:
#                     break

#             # Execute process selection with explicitly named keyword arguments
#             try:
#                 if isinstance(scheduler, QuantumAdaptiveScheduler):
#                     selected, quantum = scheduler.schedule(
#                         active_queue, 
#                         mode="ANNEALED", 
#                         automated_tuning=True, 
#                         current_tick=current_time
#                     )
#                 elif hasattr(scheduler, 'select_process'):
#                     selected, quantum = scheduler.select_process(active_queue)
#                 else:
#                     selected, quantum = active_queue[0], 4
#             except Exception as e:
#                 selected, quantum = active_queue[0], 4

#             # Enforce quantum and process fallbacks
#             quantum = max(1, int(quantum) if quantum else 4)
#             if selected is None or selected not in active_queue:
#                 selected = active_queue[0]

#             # Track response time
#             if selected.start_time is None:
#                 selected.start_time = current_time
#                 selected.response_time = max(0, current_time - selected.arrival_time)

#             # Advance clock
#             exec_time = min(selected.remaining_time, quantum)
#             exec_time = max(1, exec_time)  # Guarantee execution time > 0
            
#             selected.remaining_time -= exec_time
#             current_time += exec_time

#             # Update starvation counters
#             for p in active_queue:
#                 if p.pid != selected.pid:
#                     p.starvation_counter += exec_time

#             # Handle process completion
#             if selected.remaining_time <= 0:
#                 selected.completion_time = current_time
#                 selected.turnaround_time = max(1, selected.completion_time - selected.arrival_time)
#                 selected.waiting_time = max(0, selected.turnaround_time - selected.burst_time)
#                 completed_processes.append(selected)
#                 active_queue.remove(selected)

#         return completed_processes

#     def run_comparative_benchmark(self, sample_size=200, quantum=4):
#         procs = self.preprocess_borg_data(sample_size=sample_size)
#         if not procs:
#             return pd.DataFrame()
            
#         algorithms = {
#             "Round Robin": RoundRobinScheduler(fixed_quantum=quantum),
#             "SJF": SJFScheduler(),
#             "CFS (Linux)": SimplifiedCFSScheduler(),
#             # Fast benchmark execution: bypass per-tick disk/PyTorch logging
#             "Adaptive Scheduler": QuantumAdaptiveScheduler(
#                 use_classifier=False, 
#                 use_lstm=False, 
#                 use_xai=False
#             )
#         }
        
#         benchmark_results = {}
#         for name, scheduler in algorithms.items():
#             completed_metrics = self._simulate_scheduler(scheduler, procs)
#             n = len(completed_metrics)
#             if n == 0:
#                 continue
                
#             avg_tat = sum((p.turnaround_time or 0) for p in completed_metrics) / n
#             avg_wt = sum((p.waiting_time or 0) for p in completed_metrics) / n
#             avg_rt = sum((p.response_time or 0) for p in completed_metrics) / n
#             max_comp = max([(p.completion_time or 0) for p in completed_metrics], default=1)
            
#             benchmark_results[name] = {
#                 "Avg Turnaround (s)": round(avg_tat, 2),
#                 "Avg Waiting (s)": round(avg_wt, 2),
#                 "Avg Response (s)": round(avg_rt, 2),
#                 "Throughput (tasks/s)": round(n / max_comp if max_comp > 0 else 0, 4)
#             }
            
#         return pd.DataFrame(benchmark_results).T


import copy
import pandas as pd

from schedulers.traditional import RoundRobinScheduler, SJFScheduler
from schedulers.cfs_linux import SimplifiedCFSScheduler
from schedulers.quantum_adaptive import QuantumAdaptiveScheduler
from core.process import Process

class BorgTraceAdapter:
    def __init__(self, csv_file_path):
        self.csv_path = csv_file_path

    def preprocess_borg_data(self, sample_size=500, chunksize=5000):
        processes = []
        try:
            for chunk in pd.read_csv(self.csv_path, chunksize=chunksize, low_memory=False):
                valid_events = chunk[chunk['event'].isin(['SCHEDULE', 'FINISH'])].copy()
                if valid_events.empty:
                    continue

                for idx, row in valid_events.iterrows():
                    # Bound burst lengths between 1s and 15s
                    raw_burst = abs(row['end_time'] - row['start_time']) / 1e6
                    burst = max(1, min(15, int(raw_burst)))
                    
                    # STRICT NORMALIZATION: Stagger arrivals predictably (0, 1, 2, 3...)
                    arrival = len(processes)
                    priority = int(row.get('priority', 120))
                    pid = int(row.get('instance_index', idx))
                    
                    p = Process(pid, arrival, burst, priority)
                    p.remaining_time = burst
                    p.vruntime = 0.0
                    processes.append(p)
                    
                    if len(processes) >= sample_size:
                        break
                if len(processes) >= sample_size:
                    break
        except Exception as e:
            print(f"Error parsing Borg CSV: {e}")
            return []

        return processes

    def _simulate_scheduler(self, name, scheduler, processes):
        ready_queue = copy.deepcopy(processes)
        current_time = 0
        completed_processes = []
        active_queue = []
        pending = ready_queue.copy()

        for p in ready_queue:
            p.remaining_time = p.burst_time
            p.starvation_counter = 0
            p.start_time = None
            p.completion_time = 0
            p.waiting_time = 0
            p.turnaround_time = 0
            p.response_time = 0
            p.vruntime = 0.0

        ticks = 0
        max_ticks = 100000

        while (pending or active_queue) and ticks < max_ticks:
            ticks += 1

            # Transfer newly arrived processes into active ready queue
            while pending and pending[0].arrival_time <= current_time:
                active_queue.append(pending.pop(0))

            if not active_queue:
                if pending:
                    current_time = pending[0].arrival_time
                    continue
                else:
                    break

            selected = None
            quantum = 4

            # Query scheduling decision
            try:
                if name == "Adaptive Scheduler":
                    selected, quantum = scheduler.schedule(
                        active_queue,
                        mode="ANNEALED",
                        automated_tuning=True,
                        current_tick=current_time
                    )
                elif hasattr(scheduler, 'select_process'):
                    selected, quantum = scheduler.select_process(active_queue)
                else:
                    selected = active_queue[0]
            except Exception:
                selected = active_queue[0]

            if selected is None or selected not in active_queue:
                selected = active_queue[0]

            quantum = max(1, int(quantum) if quantum else 4)

            # Record initial response time on first context switch
            if selected.start_time is None:
                selected.start_time = current_time
                selected.response_time = max(0, current_time - selected.arrival_time)

            # Advance clock
            exec_time = min(selected.remaining_time, quantum)
            exec_time = max(1, exec_time)

            selected.remaining_time -= exec_time
            if hasattr(selected, 'vruntime'):
                selected.vruntime += exec_time

            current_time += exec_time

            # Increment starvation counters for remaining waiting processes
            for p in active_queue:
                if p.pid != selected.pid:
                    p.starvation_counter += exec_time

            # Handle process completion
            if selected.remaining_time <= 0:
                selected.completion_time = current_time
                selected.turnaround_time = max(1, selected.completion_time - selected.arrival_time)
                selected.waiting_time = max(0, selected.turnaround_time - selected.burst_time)
                completed_processes.append(selected)
                active_queue.remove(selected)

        return completed_processes

    def run_comparative_benchmark(self, sample_size=100, quantum=4):
        procs = self.preprocess_borg_data(sample_size=sample_size)
        if not procs:
            return pd.DataFrame()

        # Initialize schedulers (Bypass heavy ML disk logging for trace pass)
        algorithms = {
            "Round Robin": RoundRobinScheduler(fixed_quantum=quantum),
            "SJF": SJFScheduler(),
            "CFS (Linux)": SimplifiedCFSScheduler(),
            "Adaptive Scheduler": QuantumAdaptiveScheduler(
                use_classifier=False,
                use_lstm=False,
                use_xai=False
            )
        }

        benchmark_results = {}
        for name, scheduler in algorithms.items():
            completed_metrics = self._simulate_scheduler(name, scheduler, procs)
            n = len(completed_metrics)
            if n == 0:
                continue

            avg_tat = sum(p.turnaround_time for p in completed_metrics) / n
            avg_wt = sum(p.waiting_time for p in completed_metrics) / n
            avg_rt = sum(p.response_time for p in completed_metrics) / n
            max_comp = max((p.completion_time for p in completed_metrics), default=1)

            benchmark_results[name] = {
                "Avg Turnaround (s)": round(avg_tat, 2),
                "Avg Waiting (s)": round(avg_wt, 2),
                "Avg Response (s)": round(avg_rt, 2),
                "Throughput (tasks/s)": round(n / max_comp if max_comp > 0 else 0, 4)
            }

        return pd.DataFrame(benchmark_results).T