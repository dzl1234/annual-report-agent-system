from pathlib import Path


class ParserAgent:
    """Parse TXT/PDF paths into cleaned text for the demo workflow."""

    def run(self, file_path: str) -> str:
        print("[INFO] Parser Agent running...")

        path = Path(file_path)
        if path.exists() and path.suffix.lower() == ".txt":
            raw_text = path.read_text(encoding="utf-8", errors="ignore")
        elif path.exists() and path.suffix.lower() == ".pdf":
            raw_text = self._mock_pdf_parse(path)
        else:
            raw_text = self._sample_annual_report_text()

        cleaned_text = " ".join(raw_text.split())
        return cleaned_text

    def _mock_pdf_parse(self, path: Path) -> str:
        return (
            f"PDF文件 {path.name} 已进入解析流程。"
            "外网展示版本使用模拟PDF解析结果，内网版本接入正式文档解析服务。"
        )

    def _sample_annual_report_text(self) -> str:
        return (
            "公司持续推进数据资产管理、数据治理和数字化转型。"
            "报告期内，公司建立数据质量监控机制，加强数据安全与合规管理。"
            "部分业务仍处于探索阶段，未来可能受到宏观环境和政策变化影响。"
            "公司将持续优化内部控制，提升信息披露质量和经营效率。"
        )
