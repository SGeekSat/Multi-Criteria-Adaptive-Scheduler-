"""
core/xai_engine.py

Explainability Layer (XAI).
Logs every scheduling decision with full weight decomposition,
and computes SHAP feature attributions for the workload classifier.
"""

import numpy as np
import pandas as pd


class XAIEngine:
    def __init__(self):
        self.decision_log = []   # one entry per scheduling decision
        self.shap_values = None
        self.shap_feature_names = [
            "Mean Entropy", "Std Entropy", "Queue Size", "Queue Std",
            "Avg Burst Time", "Avg Starvation", "Arrival Density"
        ]

    # ------------------------------------------------------------------
    # DECISION LOGGING
    # ------------------------------------------------------------------
    def log_decision(self, tick, selected_pid, selected_process,
                     ready_queue, alpha, beta, gamma,
                     starvation_override=False, runner_up_pid=None,
                     runner_up_weight=None, entropy=0.0, quantum=4):
        """
        Called every time the scheduler makes a selection.
        Records the full weight decomposition for the selected process.
        """
        import math

        # Decompose weight into individual term contributions
        rt = selected_process.remaining_time
        sc = selected_process.starvation_counter
        pr = selected_process.priority

        alpha_contrib = alpha * (1.0 / (rt + 0.1))
        beta_contrib  = beta  * math.pow(sc, 1.5)
        gamma_contrib = gamma * (1.0 / pr)
        total_weight  = alpha_contrib + beta_contrib + gamma_contrib

        # Dominant term
        contribs = {
            "Urgency (α)": alpha_contrib,
            "Starvation (β)": beta_contrib,
            "Priority (γ)": gamma_contrib
        }
        dominant_term = max(contribs, key=contribs.get)

        # Margin over runner-up
        margin = None
        if runner_up_weight is not None:
            margin = round(total_weight - runner_up_weight, 4)

        entry = {
            "tick": tick,
            "selected_pid": selected_pid,
            "remaining_time": rt,
            "starvation_counter": sc,
            "priority": pr,
            "alpha_contribution": round(alpha_contrib, 4),
            "beta_contribution": round(beta_contrib, 4),
            "gamma_contribution": round(gamma_contrib, 4),
            "total_weight": round(total_weight, 4),
            "dominant_term": dominant_term,
            "starvation_override": starvation_override,
            "runner_up_pid": runner_up_pid,
            "margin_over_runner_up": margin,
            "entropy_at_decision": round(entropy, 4),
            "quantum_allocated": quantum,
            "queue_depth": len(ready_queue),
            "alpha": alpha,
            "beta": beta,
            "gamma": gamma,
        }
        self.decision_log.append(entry)

    # ------------------------------------------------------------------
    # EXPORT
    # ------------------------------------------------------------------
    def get_log_dataframe(self):
        """Returns full decision log as a pandas DataFrame."""
        if not self.decision_log:
            return pd.DataFrame()
        return pd.DataFrame(self.decision_log)

    def get_summary_stats(self):
        """Returns high-level summary of decision patterns."""
        if not self.decision_log:
            return {}

        df = self.get_log_dataframe()
        override_count = df["starvation_override"].sum()
        dominant_counts = df["dominant_term"].value_counts().to_dict()

        return {
            "total_decisions": len(df),
            "starvation_overrides": int(override_count),
            "override_rate_pct": round(100 * override_count / len(df), 1),
            "dominant_term_counts": dominant_counts,
            "avg_margin": round(df["margin_over_runner_up"].dropna().mean(), 4),
            "avg_entropy": round(df["entropy_at_decision"].mean(), 4),
            "avg_queue_depth": round(df["queue_depth"].mean(), 2),
        }

    def reset(self):
        self.decision_log = []
        self.shap_values = None

    # ------------------------------------------------------------------
    # SHAP FEATURE ATTRIBUTION
    # ------------------------------------------------------------------
    def compute_shap(self, classifier_model, X_sample):
        """
        Computes SHAP values for the workload classifier predictions.
        classifier_model: trained sklearn RandomForestClassifier
        X_sample: np.array of shape (n_samples, n_features)
        Returns dict of feature -> mean |SHAP value|
        """
        try:
            import shap
            explainer = shap.TreeExplainer(classifier_model)
            shap_vals = explainer.shap_values(X_sample)

            # shap_vals is list of arrays (one per class) for multiclass RF
            # take mean absolute across all classes
            if isinstance(shap_vals, list):
                mean_abs = np.mean(
                    [np.abs(sv).mean(axis=0) for sv in shap_vals], axis=0
                )
            else:
                mean_abs = np.abs(shap_vals).mean(axis=0)

            self.shap_values = dict(zip(self.shap_feature_names, mean_abs))
            return self.shap_values
        except Exception as e:
            print(f"[XAI] SHAP computation failed: {e}")
            return {}

    def get_shap_dataframe(self):
        if not self.shap_values:
            return pd.DataFrame()
        df = pd.DataFrame(
            list(self.shap_values.items()),
            columns=["Feature", "Mean |SHAP Value|"]
        ).sort_values("Mean |SHAP Value|", ascending=False)
        return df