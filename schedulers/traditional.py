class RoundRobinScheduler:
    def __init__(self, fixed_quantum=4):
        self.quantum = fixed_quantum
        self.context_switches = 0
        self.last_pid = None

    def select_process(self, ready_queue):
        if not ready_queue:
            return None, self.quantum
        
        # Round Robin simply takes the first item in the queue array (FIFO)
        selected = ready_queue[0]
        
        if self.last_pid and self.last_pid != selected.pid:
            self.context_switches += 1
        self.last_pid = selected.pid
        
        return selected, self.quantum


class SJFScheduler:
    def __init__(self):
        self.context_switches = 0
        self.last_pid = None

    def select_process(self, ready_queue):
        if not ready_queue:
            return None, 4
        
        # Shortest Job First selects the process with the minimum remaining time
        selected = min(ready_queue, key=lambda x: x.remaining_time)
        
        if self.last_pid and self.last_pid != selected.pid:
            self.context_switches += 1
        self.last_pid = selected.pid
        
        return selected, selected.remaining_time  # Run to completion (or next preemption tick)