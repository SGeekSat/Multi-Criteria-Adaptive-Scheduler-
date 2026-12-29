import uuid
from core.dataset_handler import DatasetHandler
from core.storage_engine import StorageEngine
from schedulers.quantum_adaptive import QuantumAdaptiveScheduler
from main import run_simulation_engine

print("==================================================================")
print("     UPGRADING TO PRODUCTION DATASET & SQLITE STORAGE PLATFORM     ")
print("==================================================================")

# 1. Establish permanent workspace components
storage = StorageEngine()
run_id = f"RUN_{str(uuid.uuid4())[:6].upper()}"

# 2. Generate and pull baseline dataset metrics from CSV file
DatasetHandler.generate_and_save_trace_csv("production_trace.csv", num_jobs=100)
loaded_workload = DatasetHandler.load_trace_to_pcbs("production_trace.csv")
print(f"[Engine] Successfully structured {len(loaded_workload)} jobs from trace file.")

# 3. Instantiate our scheduler
quantum_scheduler = QuantumAdaptiveScheduler(alpha=1.2, beta=1.8, gamma=0.5)

# 4. Trigger execution stream
print(f"\n[Simulation] Firing execution batch execution under tracking ID: {run_id}...")
finished_jobs, context_switches = run_simulation_engine(quantum_scheduler, loaded_workload, "QUANTUM_ANNEALED")

# 5. Extract calculated macro metrics
avg_wait = sum(p.waiting_time for p in finished_jobs) / len(finished_jobs)
avg_tat = sum(p.turnaround_time for p in finished_jobs) / len(finished_jobs)

# Calculate Jain's Fairness Index for the waiting profiles
numerator = sum(p.waiting_time for p in finished_jobs) ** 2
denominator = len(finished_jobs) * sum(p.waiting_time ** 2 for p in finished_jobs)
jains_fairness = numerator / denominator if denominator > 0 else 1.0

# 6. Extract raw runtime logs from telemetry channels inside scheduler instance
telemetry_data = {
    "entropy": quantum_scheduler.entropy_history,
    "temperature": quantum_scheduler.temperature_history,
    "quantum": quantum_scheduler.quantum_history
}

# 7. Commit securely to Database Vault
print("[Storage] Syncing and indexing performance arrays inside SQL database engine...")
storage.save_run_results(
    run_id=run_id,
    scenario="PRODUCTION_TRACE_100",
    scheduler="QUANTUM_ANNEALED",
    avg_wait=avg_wait,
    avg_tat=avg_tat,
    context_switches=context_switches,
    fairness=jains_fairness,
    history_dict=telemetry_data
)

print("-" * 66)
print("🏁 EXPERIMENTAL LOG RECORD COMPLETE:")
print(f" -> Database Tracking Identifier : {run_id}")
print(f" -> Real trace dataset Average Waiting Time : {avg_wait:.2f} ms")
print(f" -> Context Switch Penalties Logged : {context_switches}")
print(f" -> Calculated Queue Fairness Rating: {jains_fairness:.4f}")
print("==================================================================")
print("STATUS: SUCCESS. Database is filled. Ready to plug into an advanced web UI dashboard!")