import requests
from pathlib import Path

from config import OLLAMA_URL, MODEL_NAME


# ============================================================
# Repository Paths
# ============================================================

ROOT = Path(__file__).resolve().parent.parent

PROMPT_SET = "failure-code-recommendation"

PROMPTS = (
    ROOT
    / "prompts"
    / PROMPT_SET
)

INPUTS = ROOT / "example-inputs"
OUTPUTS = ROOT / "example-outputs"


# ============================================================
# Configuration
# ============================================================

SYSTEM_PROMPT_FILE = "system-prompt.md"
EXAMPLES_FILE = "few-shot-examples.md"
USER_TEMPLATE_FILE = "user-prompt-template.md"


# ============================================================
# Startup Information
# ============================================================

print("\n============================================================")
print("Maximo AI Cookbook")
print("Chapter 02 - Failure Code Recommendation")
print("============================================================")

print("\nROOT:")
print(ROOT)

print("\nPROMPTS:")
print(PROMPTS)

print("\nINPUTS:")
print(INPUTS)

print("\nOUTPUTS:")
print(OUTPUTS)

print("\nMODEL:")
print(MODEL_NAME)

print("\n============================================================")


# ============================================================
# Utility Functions
# ============================================================

def load_file(path):
    return path.read_text(
        encoding="utf-8"
    )


def save_file(path, content):
    path.write_text(
        content,
        encoding="utf-8"
    )


# ============================================================
# Prompt Builder
# ============================================================

def build_prompt(notes):

    system_prompt = load_file(
        PROMPTS / SYSTEM_PROMPT_FILE
    )

    examples = load_file(
        PROMPTS / EXAMPLES_FILE
    )

    template = load_file(
        PROMPTS / USER_TEMPLATE_FILE
    )

    user_prompt = template.replace(
        "{{TECHNICIAN_NOTES}}",
        notes
    )

    prompt = f"""
{system_prompt}

{examples}

{user_prompt}
"""

    return prompt


# ============================================================
# Ollama Interface
# ============================================================

def ask_ollama(prompt):

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=300
    )

    response.raise_for_status()

    result = response.json()

    return result["response"]


# ============================================================
# Test Processing
# ============================================================

def process_file(input_file):

    print(
        f"\n------------------------------------------------------------"
    )

    print(
        f"Processing: {input_file.name}"
    )

    print(
        f"------------------------------------------------------------"
    )

    notes = load_file(
        input_file
    )

    prompt = build_prompt(
        notes
    )

    result = ask_ollama(
        prompt
    )

    output_name = (
        input_file
        .name
        .replace("input", "output")
    )

    output_file = OUTPUTS / output_name

    save_file(
        output_file,
        result
    )

    print(
        f"Created: {output_file.name}"
    )

    return True


# ============================================================
# Main
# ============================================================

def main():

    input_files = sorted(
        INPUTS.glob("input-*.txt")
    )

    print(
        f"\nFound {len(input_files)} test case(s).\n"
    )

    successful = 0
    failed = 0

    for input_file in input_files:

        try:

            process_file(
                input_file
            )

            successful += 1

        except Exception as ex:

            print(
                f"FAILED: {input_file.name}"
            )

            print(ex)

            failed += 1

    print(
        "\n============================================================"
    )

    print(
        "RUN COMPLETE"
    )

    print(
        "============================================================"
    )

    print(
        f"Successful: {successful}"
    )

    print(
        f"Failed: {failed}"
    )

    print(
        "============================================================"
    )


if __name__ == "__main__":
    main()