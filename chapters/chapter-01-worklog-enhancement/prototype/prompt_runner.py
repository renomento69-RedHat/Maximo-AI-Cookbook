import requests
from pathlib import Path

from config import OLLAMA_URL, MODEL_NAME


# ============================================================
# Repository Paths
# ============================================================

ROOT = Path(__file__).resolve().parent.parent

PROMPT_SET = "worklog-enhancement"

PROMPTS = (
    ROOT
    / "prompts"
    / PROMPT_SET
)

INPUTS = ROOT / "example-inputs"
OUTPUTS = ROOT / "example-outputs"


# ============================================================
# Startup Information
# ============================================================

print("\n============================================================")
print("Maximo AI Cookbook")
print("Chapter 01 - Work Log Enhancement")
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

print("\n============================================================\n")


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
# File Processing
# ============================================================

def process_file(input_file):

    print("\n------------------------------------------------------------")
    print(f"Processing: {input_file.name}")
    print("------------------------------------------------------------")

    notes = load_file(input_file)

    prompt = build_prompt(notes)

    result = ask_ollama(prompt)

    output_file = OUTPUTS / input_file.name.replace(
        "input",
        "output"
    )

    save_file(
        output_file,
        result
    )

    print(f"Created: {output_file.name}")

    return True


# ============================================================
# Main
# ============================================================

def main():

    OUTPUTS.mkdir(
        exist_ok=True
    )

    input_files = sorted(
        INPUTS.glob("input-*.txt")
    )

    print(f"Found {len(input_files)} test case(s).\n")

    if len(input_files) == 0:

        print(
            "ERROR: No input files found."
        )

        return

    successful = 0

    for input_file in input_files:

        try:

            process_file(
                input_file
            )

            successful += 1

        except Exception as e:

            print(
                f"\nERROR processing "
                f"{input_file.name}"
            )

            print(str(e))

    print("\n============================================================")
    print("RUN COMPLETE")
    print("============================================================")
    print(
        f"Successful: {successful}"
    )
    print(
        f"Failed: {len(input_files) - successful}"
    )
    print("============================================================\n")


if __name__ == "__main__":
    main()