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
# Version 3 Configuration
# ============================================================

SYSTEM_PROMPT_FILE = "system-prompt-v2.md"
EXAMPLES_FILE = "few-shot-examples-v2.md"

TEST_CASE = "input-006.txt"

OUTPUT_FILE = "output-006-v3.txt"


# ============================================================
# Startup Information
# ============================================================

print("\n============================================================")
print("Maximo AI Cookbook")
print("Chapter 01 - Work Log Enhancement")
print("Prompt Version 3")
print("============================================================")

print("\nSYSTEM PROMPT:")
print(SYSTEM_PROMPT_FILE)

print("\nEXAMPLES FILE:")
print(EXAMPLES_FILE)

print("\nTEST CASE:")
print(TEST_CASE)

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
        PROMPTS / SYSTEM_PROMPT_FILE
    )

    examples = load_file(
        PROMPTS / EXAMPLES_FILE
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
# Main
# ============================================================

def main():

    input_file = INPUTS / TEST_CASE

    print(f"Running: {input_file.name}\n")

    notes = load_file(
        input_file
    )

    prompt = build_prompt(
        notes
    )

    result = ask_ollama(
        prompt
    )

    output_file = (
        OUTPUTS
        / OUTPUT_FILE
    )

    save_file(
        output_file,
        result
    )

    print(
        f"Created: {output_file.name}"
    )

    print("\n============================================================")
    print("MODEL OUTPUT")
    print("============================================================\n")

    print(result)

    print("\n============================================================")


if __name__ == "__main__":
    main()