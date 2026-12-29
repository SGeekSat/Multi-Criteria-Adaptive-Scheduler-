import sqlite3
import json

class StorageEngine:
    def __init__(self, db_name="simulation_vault.db"):
        self.db_name = db_name
        self.init_db()

    def init_db(self):
        """Initializes relational tables for structured experiment telemetry storage."""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Table 1: Meta Summary of the execution run
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS experiment_runs (
                run_id TEXT PRIMARY KEY,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                scenario_name TEXT,
                scheduler_name TEXT,
                avg_waiting_time REAL,
                avg_turnaround_time REAL,
                total_context_switches INTEGER,
                jains_fairness REAL
            )
        """)
        
        # Table 2: High-density time series logging (For plotting live waves in the UI)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS time_series_telemetry (
                run_id TEXT,
                tick INTEGER,
                entropy REAL,
                temperature REAL,
                quantum INTEGER,
                FOREIGN KEY(run_id) REFERENCES experiment_runs(run_id)
            )
        """)
        conn.commit()
        conn.close()

    def save_run_results(self, run_id, scenario, scheduler, avg_wait, avg_tat, context_switches, fairness, history_dict=None):
        """Persists structural simulation conclusions to disk."""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO experiment_runs (run_id, scenario_name, scheduler_name, avg_waiting_time, avg_turnaround_time, total_context_switches, jains_fairness)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (run_id, scenario, scheduler, avg_wait, avg_tat, context_switches, fairness))
        
        if history_dict:
            # Unpack and stream historical values for graphical analytics
            for i in range(len(history_dict.get('entropy', []))):
                cursor.execute("""
                    INSERT INTO time_series_telemetry (run_id, tick, entropy, temperature, quantum)
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    run_id, 
                    i, 
                    history_dict['entropy'][i], 
                    history_dict['temperature'][i], 
                    history_dict['quantum'][i]
                ))
                
        conn.commit()
        conn.close()
    def fetch_historical_summaries(self):
        """Retrieves a summary profile of all recorded experimental runs for historical tracking."""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("SELECT run_id, timestamp, scenario_name, scheduler_name, avg_waiting_time, total_context_switches, jains_fairness FROM experiment_runs ORDER BY timestamp DESC")
        rows = cursor.fetchall()
        conn.close()
        return rows

    def fetch_time_series(self, run_id):
        """Retrieves continuous time-series arrays for graph reconstruction."""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("SELECT tick, entropy, temperature, quantum FROM time_series_telemetry WHERE run_id = ? ORDER BY tick ASC", (run_id,))
        rows = cursor.fetchall()
        conn.close()
        return rows