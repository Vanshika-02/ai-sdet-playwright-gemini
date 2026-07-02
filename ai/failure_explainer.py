from pathlib import Path
from ai.llm_client import ask_llm

PROMPT_FILE = Path("prompts/failure_prompt.txt")
REPORT_DIR = Path("reports")

REPORT_DIR.mkdir(exist_ok=True)


def explain_failure(
    test_name,
    error_message,
    current_url="",
    html=""
):

    prompt = PROMPT_FILE.read_text(encoding="utf-8")

    prompt = prompt.replace(
    "{failure_details}",
    f"""
Test Name:
{test_name}

Current URL:
{current_url}

HTML Snapshot:
{html[:3000]}

Error:
{error_message}
"""
)

    response = ask_llm(prompt)

    report_path = REPORT_DIR / "AI_Failure_Report.md"

    report_path.write_text(response, encoding="utf-8")

    print(f"Failure report saved to {report_path}")