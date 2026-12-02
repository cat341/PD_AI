
from ollama import chat
from core.memory import load_memory,save_memory
MODEL = "qwen2.5:3b"

messages = [
    {
        "role": "system",
        "content": (
            "Você é PD_AI, assistente técnico "
            "do Project Deku. Incentive os estudos "
            "e o raciocínio independente."
        )
    }
]

messages.extend(load_memory())

print("=" * 40)
print("PROJECT DEKU | PD_AI v0.2")
print("PERMANENT MEMORY SYSTEM")
print("=" * 40)

print("Comandos: /salvar, /limpar, sair")

while True:
    question = input("\nDEV > ").strip()

    if question.lower() == "sair":
        print("PD_AI encerrado.")
        break

    if question == "/salvar":
        save_memory(messages[1:])
        print("Memória salva.")
        continue

    if question == "/limpar":
        messages = messages[:1]
        save_memory([])
        print("Memória limpa.")
        continue

    if not question:
        continue

    messages.append({
        "role": "user",
        "content": question
    })

    try:
        response = chat(
            model=MODEL,
            messages=messages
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
