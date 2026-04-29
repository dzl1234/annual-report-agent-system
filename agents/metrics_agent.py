from agents.nlp_agent import NLPResult


class MetricsAgent:
    """Calculate lightweight financial disclosure metrics."""

    def run(self, text: str, nlp_result: NLPResult) -> dict[str, float]:
        word_count = max(len(text), 1)
        sentence_count = max(
            len(nlp_result.effective_sentences) + len(nlp_result.vague_sentences),
            1,
        )

        metrics = {
            "keyword_density": round(len(nlp_result.keywords) / word_count, 4),
            "information_content": round(len(nlp_result.effective_sentences) / sentence_count, 4),
            "ambiguity_index": round(len(nlp_result.vague_sentences) / sentence_count, 4),
            "text_length": float(word_count),
        }

        print("[INFO] Metrics calculated")
        return metrics
