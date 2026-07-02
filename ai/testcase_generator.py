import json
from pathlib import Path

from llm_client import ask_llm


PROMPT_DIR = Path("prompts")
OUTPUT_DIR = Path("generated_tests")

OUTPUT_DIR.mkdir(exist_ok=True)


def generate(module_name, prompt_file):

    print(f"\nGenerating {module_name} test cases...")

    prompt = (PROMPT_DIR / prompt_file).read_text(encoding="utf-8")

    response = ask_llm(prompt)

    output_file = OUTPUT_DIR / f"{module_name.lower()}_testcases.json"

    output_file.write_text(response, encoding="utf-8")

    print(f"Saved to {output_file}")


if __name__ == "__main__":

    generate("login", "login_prompt.txt")
    generate("dashboard", "dashboard_prompt.txt")
    generate("api", "api_prompt.txt")