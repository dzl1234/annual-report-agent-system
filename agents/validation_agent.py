class ValidationAgent:
    """Validate workflow output completeness and flag abnormal results."""

    REQUIRED_FIELDS = ["risk_score", "keywords", "metrics"]

    def run(self, result: dict) -> dict:
        missing_fields = [field for field in self.REQUIRED_FIELDS if field not in result]
        risk_score = result.get("risk_score")

        warnings = []
        if missing_fields:
            warnings.append(f"Missing fields: {', '.join(missing_fields)}")
        if not isinstance(risk_score, (int, float)) or not 0 <= risk_score <= 1:
            warnings.append("Risk score is outside expected range [0, 1].")

        result["validation"] = {
            "passed": not warnings,
            "warnings": warnings,
        }
        return result
