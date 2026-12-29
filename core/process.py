import uuid

class Process:
    def __init__(self, arrival_time, burst_time, priority=1, process_type="MIXED"):
        self.pid = str(uuid.uuid4())[:8]  # Unique Process ID
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.remaining_time = burst_time
        self.priority = priority          # Lower number = Higher priority (1 is highest)
        self.process_type = process_type  # "CPU_BOUND", "IO_BOUND", or "MIXED"
        
        # Simulation Tracking Metrics
        self.start_time = None
        self.completion_time = None
        self.waiting_time = 0
        self.turnaround_time = 0
        self.last_served_tick = arrival_time
        
        # Quantum-Inspired Quantum Metrics
        self.weight = 0.0
        self.probability = 0.0
        self.starvation_counter = 0  # Ticks spent in ready queue without CPU time

    def update_waiting_time(self, current_tick):
        """Updates waiting time and increments starvation risk."""
        if self.remaining_time > 0:
            self.waiting_time += 1
            self.starvation_counter += 1

    def reset_starvation(self):
        """Reset starvation counter when the process gets CPU time."""
        self.starvation_counter = 0

    def calculate_turnaround(self):
        self.turnaround_time = self.completion_time - self.arrival_time