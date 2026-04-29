from dataclasses import dataclass


@dataclass
class NLPResult:
    keywords: list[str]
    effective_sentences: list[str]
    vague_sentences: list[str]


class NLPAgent:
    """Extract demo keywords and sentence-level signals."""

    KEYWORDS = [
        "数据资产",
        "数据治理",
        "数字化转型",
        "数据安全",
        "合规",
        "内部控制",
        "信息披露",
    ]
    VAGUE_TERMS = ["可能", "预计", "探索", "不确定", "未来", "持续"]

    def run(self, text: str) -> NLPResult:
        sentences = self._split_sentences(text)
        keywords = [keyword for keyword in self.KEYWORDS if keyword in text]
        vague_sentences = [
            sentence
            for sentence in sentences
            if any(term in sentence for term in self.VAGUE_TERMS)
        ]
        effective_sentences = [
            sentence
            for sentence in sentences
            if any(keyword in sentence for keyword in self.KEYWORDS)
        ]

        print("[INFO] NLP analysis complete")
        return NLPResult(
            keywords=keywords,
            effective_sentences=effective_sentences,
            vague_sentences=vague_sentences,
        )

    def _split_sentences(self, text: str) -> list[str]:
        normalized = text.replace("。", ".").replace("；", ".").replace(";", ".")
        return [sentence.strip() for sentence in normalized.split(".") if sentence.strip()]
