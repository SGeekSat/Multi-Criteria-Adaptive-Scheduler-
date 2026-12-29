import pandas as pd
import numpy as np
import os
from core.process import Process

class DatasetHandler:
    @staticmethod
    def generate_and_save_trace_csv(filename="workload_trace.csv", num_jobs=150):
        """Generates a permanent benchmark trace dataset on disk in standard CSV format."""
        np.random.seed(42)  # For scientific replicability
        
        job_ids = [f"JOB_{i:03d}" for i in range(1, num_jobs + 1)]
        arrival_times = sorted(np.random.poisson(lam=12, size=num_jobs).cumsum())
        burst_times = np.random.exponential(scale=18, size=num_jobs).astype(int) + 2
        priorities = np.random.randint(1, 6, size=num_jobs)
        
        df = pd.DataFrame({
            "job_id": job_ids,
            "arrival_time": arrival_times,
            "burst_time": burst_times,
            "priority": priorities
        })
        df.to_csv(filename, index=False)
        print(f"[Dataset] Permanent baseline benchmark trace file written to: '{filename}'")

    @staticmethod
    def load_trace_to_pcbs(filename="workload_trace.csv"):
        """Reads the structural CSV dataset and translates rows back into ready execution PCB instances."""
        if not os.path.exists(filename):
            DatasetHandler.generate_and_save_trace_csv(filename)
            
        df = pd.read_csv(filename)
        processes = []
        for _, row in df.iterrows():
            # Dynamically classify process types based on mathematical bounds
            p_type = "CPU_BOUND" if row['burst_time'] > 25 else ("IO_BOUND" if row['burst_time'] < 6 else "MIXED")
            
            p = Process(
                arrival_time=int(row['arrival_time']),
                burst_time=int(row['burst_time']),
                priority=int(row['priority']),
                process_type=p_type
            )
            # Tag customized trace ID over default UUID
            p.pid = str(row['job_id'])
            processes.append(p)
            
        return sorted(processes, key=lambda x: x.arrival_time)