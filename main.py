from ollama import chat

MODEL = "qwen2.5:3b"

messages = [
    {
        "role": "system",
        "content": (
            "Você é PD_AI, assistente técnico do "
            "Project Deku. Auxilie em estudos, "
            "Programação e pesquisas científicas. "
            "Responda em português, incentive "
            "o raciocínio lógico independente e reconheça "
            "quando não souber uma resposta."
        )
    }
]

print("=" * 40)
print("PROJECT DEKU | PD_AI v0.1")
print("=" * 40)

while True:
    question = input("\nDEV > ").strip()

    if question.lower == "sair":
        print("PD_AI encecrrado.")
        break

    if not question:
        continue

    messages.append({
        "role": "user",
        "content": question
    })

    try:
        response = chat(
            model=MODEL,
            messages=messages,
        )
        answer = response.message.content

        messages.append({
            "role": "assistant",
            "content": answer
        })

        print(f"\nPD_AI > {answer}")

    except Exception as error:
        messages.pop()
        print(f"Erro: {error}")
