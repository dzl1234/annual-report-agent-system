from datetime import date
from pathlib import Path

from agents.metrics_agent import MetricsAgent
from agents.model_agent import ModelAgent
from agents.nlp_agent import NLPAgent
from agents.parser_agent import ParserAgent
from agents.validation_agent import ValidationAgent


class AnnualReportWorkflow:
    """Coordinate parser, NLP, metrics, model and validation agents."""

    def __init__(self, log_dir: str = "logs", output_dir: str = "output") -> None:
        self.parser_agent = ParserAgent()
        self.nlp_agent = NLPAgent()
        self.metrics_agent = MetricsAgent()
        self.model_agent = ModelAgent()
        self.validation_agent = ValidationAgent()
        self.log_dir = Path(log_dir)
        self.output_dir = Path(output_dir)
        self.log_dir.mkdir(exist_ok=True)
        self.output_dir.mkdir(exist_ok=True)

    def run(self, file_path: str = "data/sample_report.txt") -> dict:
        self._write_demo_log()

        text = self.parser_agent.run(file_path)

        nlp_result = self.nlp_agent.run(text)

        metrics = self.metrics_agent.run(text, nlp_result)
        risk_score = self.model_agent.run(metrics)

        result = {
            "risk_score": risk_score,
            "keywords": nlp_result.keywords,
            "metrics": metrics,
            "effective_sentences": nlp_result.effective_sentences,
            "vague_sentences": nlp_result.vague_sentences,
        }
        result = self.validation_agent.run(result)

        self._write_runtime_log(risk_score)

        print("[SUCCESS] Workflow completed")
        return result

    def _write_demo_log(self) -> None:
        log_file = self.log_dir / "demo_workflow.log"
        log_file.write_text(
            "\n".join(
                [
                    "[2026-04-01] Task started",
                    "[2026-04-01] Parsed 12000 words",
                    "[2026-04-01] Extracted 320 keywords",
                    "[2026-04-01] Risk Score: 0.68",
                    "[2026-04-01] Task completed",
                ]
            )
            + "\n",
            encoding="utf-8",
        )

    def _write_runtime_log(self, risk_score: float) -> None:
        log_file = self.log_dir / "runtime.log"
        today = date.today().isoformat()
        with log_file.open("a", encoding="utf-8") as file:
            file.write(f"[{today}] Risk Score: {risk_score:.2f}\n")
