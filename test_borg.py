# # Save as test_borg.py in your QuantSch root folder and run: python test_borg.py
# from core.borg_adapter import BorgTraceAdapter

# print("1. Initializing Adapter...")
# adapter = BorgTraceAdapter("borg_traces_data.csv")

# print("2. Preprocessing Borg Data...")
# procs = adapter.preprocess_borg_data(sample_size=100)
# print(f"   Loaded {len(procs)} processes successfully.")

# print("3. Running Benchmark...")
# df = adapter.run_comparative_benchmark(sample_size=100, quantum=4)
# print("\n--- RESULTS ---")
# print(df)
import pandas as pd
import copy
import traceback

from schedulers.traditional import RoundRobinScheduler, SJFScheduler
from schedulers.cfs_linux import SimplifiedCFSScheduler
from schedulers.quantum_adaptive import QuantumAdaptiveScheduler
from core.process import Process

print("1. Reading Trace...")
df = pd.read_csv("borg_traces_data.csv", nrows=1000, low_memory=False)
valid = df[df['event'].isin(['SCHEDULE', 'FINISH'])].head(100).copy()

processes = []
for idx, row in valid.iterrows():
    # Enforce normalized arrival times relative to sequence index
    arrival = len(processes)
    burst = max(1, min(20, int(abs(row['end_time'] - row['start_time']) / 1e6)))
    priority = int(row.get('priority', 120))
    pid = int(row.get('instance_index', idx))
    
    p = Process(pid, arrival, burst, priority)
    p.remaining_time = burst
    p.vruntime = 0.0
    processes.append(p)

print(f"2. Built {len(processes)} fresh process objects.")

# Schedulers
algorithms = {
    "Round Robin": RoundRobinScheduler(fixed_quantum=4),
    "SJF": SJFScheduler(),
    "CFS (Linux)": SimplifiedCFSScheduler(),
    "Adaptive Scheduler": QuantumAdaptiveScheduler(
        use_classifier=False, use_lstm=False, use_xai=False
    )
}

def test_single_scheduler(name, sched, procs):
    ready_queue = copy.deepcopy(procs)
    current_time = 0
    completed = []
    active = []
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
    while (pending or active) and ticks < 10000:
        ticks += 1
        while pending and pending[0].arrival_time <= current_time:
            active.append(pending.pop(0))

        if not active:
            if pending:
                current_time = pending[0].arrival_time
                continue
            else:
                break

        # Attempt process selection and log exact errors
        try:
            if name == "Adaptive Scheduler":
                selected, quantum = sched.schedule(
                    active, mode="ANNEALED", automated_tuning=False, current_tick=current_time
                )
            elif hasattr(sched, 'select_process'):
                selected, quantum = sched.select_process(active)
            else:
                selected, quantum = active[0], 4
        except Exception as e:
            print(f"\n❌ [ERROR IN {name}]: {e}")
            traceback.print_exc()
            return None

        quantum = max(1, int(quantum) if quantum else 4)
        if selected is None or selected not in active:
            selected = active[0]

        if selected.start_time is None:
            selected.start_time = current_time
            selected.response_time = max(0, current_time - selected.arrival_time)

        exec_time = min(selected.remaining_time, quantum)
        exec_time = max(1, exec_time)

        selected.remaining_time -= exec_time
        if hasattr(selected, 'vruntime'):
            selected.vruntime += exec_time

        current_time += exec_time

        for p in active:
            if p.pid != selected.pid:
                p.starvation_counter += exec_time

        if selected.remaining_time <= 0:
            selected.completion_time = current_time
            selected.turnaround_time = max(1, selected.completion_time - selected.arrival_time)
            selected.waiting_time = max(0, selected.turnaround_time - selected.burst_time)
            completed.append(selected)
            active.remove(selected)

    return completed

print("\n3. Testing Schedulers Individually:")
results = {}
for name, sched in algorithms.items():
    print(f"-> Testing {name}...")
    res = test_single_scheduler(name, sched, processes)
    if res:
        n = len(res)
        avg_tat = sum(p.turnaround_time for p in res) / n
        avg_wt = sum(p.waiting_time for p in res) / n
        avg_rt = sum(p.response_time for p in res) / n
        max_comp = max(p.completion_time for p in res)
        results[name] = {
            "Avg Turnaround (s)": round(avg_tat, 2),
            "Avg Waiting (s)": round(avg_wt, 2),
            "Avg Response (s)": round(avg_rt, 2),
            "Throughput (tasks/s)": round(n / max_comp, 4)
        }

print("\n--- RESULTS TABLE ---")
if results:
    print(pd.DataFrame(results).T)