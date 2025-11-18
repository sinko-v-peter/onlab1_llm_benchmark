from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

MODELS = [
    "qwen2.5-coder:0.5b",
    "phi3.5",
    "deepseek-r1:8b",
]


def make_llm(model_name: str) -> ChatOllama:
    return ChatOllama(
        model=model_name,
        base_url="http://ollama:11434",
        temperature=0.0,
    )


def run_single_prompt(model_name: str, prompt: str) -> str:
    llm = make_llm(model_name)
    messages = [
        SystemMessage(
            content=(
                "You are a helpful assistant for a telecom software engineer. "
                "Answer concisely, in 3-6 bullet points."
            )
        ),
        HumanMessage(content=prompt),
    ]
    response = llm.invoke(messages)
    return response.content


def main():
    prompts = {
        "5g_signaling": (
            "Explain what a 5G NAS signaling message is and what information "
            "it typically contains."
        ),
        "debug_scenario": (
            "A UE cannot complete the registration procedure in a 5G network. "
            "List a short step-by-step debugging checklist."
        ),
    }

    for model in MODELS:
        print("=" * 80)
        print(f"MODEL: {model}")
        print("=" * 80)

        for name, prompt in prompts.items():
            print(f"--- TASK: {name} ---")
            answer = run_single_prompt(model, prompt)
            if len(answer) > 600:
                answer_preview = answer[:600] + " [...]"
            else:
                answer_preview = answer
            print(answer_preview)
            print()

    print("DONE.")


if __name__ == "__main__":
    main()