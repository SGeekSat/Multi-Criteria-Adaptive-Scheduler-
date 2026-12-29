class SimplifiedCFSScheduler:
    def __init__(self, latency_target=6):
        self.latency_target = latency_target
        self.context_switches = 0
        self.last_pid = None

    def select_process(self, ready_queue):
        if not ready_queue:
            return None, 4
            
        # CFS selects the process with the absolute lowest virtual runtime (vruntime)
        # Note: We initialize vruntime to 0 if it doesn't exist on the process yet
        for p in ready_queue:
            if not hasattr(p, 'vruntime'):
                p.vruntime = 0.0
                
        selected = min(ready_queue, key=lambda x: x.vruntime)
        
        # Dynamic time slice allocation based on queue density
        tau = max(1, round(self.latency_target / len(ready_queue)))
        
        if self.last_pid and self.last_pid != selected.pid:
            self.context_switches += 1
        self.last_pid = selected.pid
        
        return selected, tau