import os
import time
import textwrap
import requests

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://ollama:11434")

MODELS = [
    "qwen2.5-coder:0.5b",
    "phi3.5",
    "deepseek-r1:8b",
]

PROMPTS = {
    "reading_comprehension": (
        "Read this short description and answer a question.\n\n"
        "5G core network is responsible for mobility management, "
        "session management and interworking with previous generations.\n\n"
        "Question: Which component is responsible for managing user sessions?"
    ),
    "reasoning": (
        "You are a telecom engineer. A device cannot attach to the 5G network.\n"
        "List 3 plausible root causes in bullet points."
    ),
    "code_generation": (
        "Write a short Python function that parses a log line in the format:\n"
        "'[LEVEL] [TIMESTAMP] [MODULE] message...' and returns a dict with keys "
        "'level', 'timestamp', 'module', and 'message'."
    ),
}


def call_model(model: str, prompt: str) -> dict:
    start = time.perf_counter()
    resp = requests.post(
        f"{OLLAMA_HOST}/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "stream": False,
        },
        timeout=600,
    )
    duration = time.perf_counter() - start
    resp.raise_for_status()
    data = resp.json()
    data["latency_sec"] = duration
    return data


def main():
    print(f"Using Ollama host: {OLLAMA_HOST}\n")

    for model in MODELS:
        for task_name, prompt in PROMPTS.items():
            print("=" * 80)
            print(f"MODEL: {model} | TASK: {task_name}")
            print("-" * 80)

            result = call_model(model, prompt)

            latency = result.get("latency_sec", 0.0)
            eval_count = result.get("eval_count")
            prompt_eval_count = result.get("prompt_eval_count")
            response_text = result.get("response", "")

            print(f"Latency: {latency:.2f} s")
            if prompt_eval_count is not None and eval_count is not None:
                print(
                    f"Tokens: prompt={prompt_eval_count}, "
                    f"completion={eval_count}, total={prompt_eval_count + eval_count}"
                )

            preview = textwrap.shorten(response_text, width=400, placeholder=" [...]")
            print("\nResponse preview:")
            print(preview)
            print()

    print("=" * 80)
    print("DONE.")


if __name__ == "__main__":
    main()
