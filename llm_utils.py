import subprocess

def get_llm_explanation(scenario_desc: str, choice_desc: str, score: int) -> str:
    prompt = (
        f"Scenario: {scenario_desc}\n"
        f"Player chose: {choice_desc}\n"
        f"Impact: {score} points.\n"
        f"Explain in simple terms why this is good or bad for personal finance."
    )

    result = subprocess.run(
        ["ollama", "run", "llama2", prompt],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        return result.stdout.strip()
    else:
        return f"⚠️ Error generating explanation:\n{result.stderr}"
