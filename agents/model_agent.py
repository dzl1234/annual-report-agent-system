class ModelAgent:
    """Produce a demo risk score using a deterministic mock model."""

    def run(self, metrics: dict[str, float]) -> float:
        ambiguity = metrics.get("ambiguity_index", 0.0)
        density = metrics.get("keyword_density", 0.0)
        information = metrics.get("information_content", 0.0)

        score = 0.45 + ambiguity * 0.35 + density * 2.0 - information * 0.1
        risk_score = min(max(score, 0.0), 1.0)

        print(f"[INFO] Risk Score: {risk_score:.2f}")
        return round(risk_score, 2)
