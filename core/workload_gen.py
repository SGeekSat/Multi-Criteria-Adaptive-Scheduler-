import numpy as np
import random
from core.process import Process

class WorkloadGenerator:
    @staticmethod
    def generate_workload(num_processes=100, scenario="CHAOTIC"):
        """
        Scenarios:
        - 'CPU_HEAVY': High burst times, low arrival rates.
        - 'IO_BURST': Short burst times, massive bursts of arrivals.
        - 'CHAOTIC': Highly unpredictable mixed workload.
        """
        processes = []
        current_time = 0
        
        for i in range(num_processes):
            # Inter-arrival time modeled via Poisson/Exponential distribution
            if scenario == "IO_BURST":
                current_time += np.random.poisson(lam=1)  # Flooding the queue
                burst_time = max(1, int(np.random.exponential(scale=4)))
                p_type = "IO_BOUND"
                priority = random.randint(2, 5)
            elif scenario == "CPU_HEAVY":
                current_time += np.random.poisson(lam=8)  # Staggered arrivals
                burst_time = max(10, int(np.random.normal(loc=50, scale=15)))
                p_type = "CPU_BOUND"
                priority = random.randint(1, 3)
            else:  # CHAOTIC MIXED
                current_time += np.random.poisson(lam=4)
                p_type = random.choice(["CPU_BOUND", "IO_BOUND", "MIXED"])
                burst_time = max(2, int(np.random.exponential(scale=15))) if p_type != "IO_BOUND" else random.randint(1, 5)
                priority = random.randint(1, 5)

            processes.append(
                Process(
                    arrival_time=current_time, 
                    burst_time=burst_time, 
                    priority=priority, 
                    process_type=p_type
                )
            )
            
        # Ensure list is sorted by arrival time
        return sorted(processes, key=lambda x: x.arrival_time)