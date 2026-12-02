import json
import requests
from pathlib import Path

from config import OLLAMA_URL, MODEL_NAME


ROOT = Path(__file__).resolve().parent.parent

PROMPT_SET = "worklog-enhancement"

PROMPTS = (
    ROOT
    / "prompts"
    / PROMPT_SET
)

print("\nPrompt Directory:")
print(PROMPTS)
print()

INPUTS = ROOT / "example-inputs"
OUTPUTS = ROOT / "example-outputs"

print("\nROOT:")
print(ROOT)

print("\nPROMPTS:")
print(PROMPTS)

print("\nINPUTS:")
print(INPUTS)

print("\nOUTPUTS:")
print(OUTPUTS)
print()


def load_file(path):
    return path.read_text(encoding="utf-8")


def build_prompt(notes):

    system_prompt = load_file(
        PROMPTS / "system-prompt.md"
    )

    examples = load_file(
        PROMPTS / "few-shot-examples.md"
    )

    template = load_file(
        PROMPTS / "user-prompt-template.md"
    )

    user_prompt = template.replace(
        "{{TECHNICIAN_NOTES}}",
        notes
    )

    print("\nUSER PROMPT AFTER REPLACEMENT:\n")
    print(user_prompt)
    print()

    return f"""
{system_prompt}

{examples}

{user_prompt}
"""


def ask_ollama(prompt):

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    return response.json()["response"]


def process_file(input_file):

    print("\nProcessing:")
    print(input_file)
    print()

    notes = load_file(input_file)

    prompt = build_prompt(notes)

    print("\n========== PROMPT ==========\n")
    print(prompt)
    print("\n============================\n")

    result = ask_ollama(prompt)

    print("\n========== MODEL OUTPUT ==========\n")
    print(result)
    print("\n==================================\n")

    output_file = OUTPUTS / input_file.name.replace(
        "input",
        "output"
    )

    output_file.write_text(
        result,
        encoding="utf-8"
    )

    print(
        f"Created: {output_file}"
    )


def main():

    OUTPUTS.mkdir(
        exist_ok=True
    )

    print("Looking for input files...")
    print(INPUTS)
    print(list(INPUTS.glob("*.txt")))

    for input_file in INPUTS.glob("*.txt"):
    process_file(input_file)

    process_file(input_file)


if __name__ == "__main__":
    main()