from core.workflow import AnnualReportWorkflow


def main() -> None:
    workflow = AnnualReportWorkflow()
    workflow.run("data/sample_report.txt")


if __name__ == "__main__":
    main()
