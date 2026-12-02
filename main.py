
from ollama import chat
from core.memory import load_memory, save_memory
from knowledge.knowledge import list_documents, load_document

MODEL = "qwen2.5:3b"

messages = [
    {
        "role": "system",
        "content": (
            "Você é PD_AI, assistente técnico "
            "do Project Deku. Incentive o "
            "raciocínio independente. "
            "Ao consultar documentos, responda "
            "com base nas informações fornecidas. "
            "Não invente informações ausentes."
        )
    }
]

messages.extend(load_memory())

print("=" * 40)
print("PROJECT DEKU | PD_AI v0.3")
print("KNOWLEDGE SYSTEM")
print("=" * 40)

print("Comandos:")
print("/arquivos")
print("/consultar arquivo.txt pergunta")
print("/salvar")
print("/limpar")
print("sair")

while True:
    question = input("\nDEV > ").strip()

    if not question:
        continue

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

    if question == "/arquivos":
        print("\nDOCUMENTOS DISPONÍVEIS:")

        for filename in list_documents():
            print("-", filename)

        continue

    prompt = question
    source = None

    try:
        if question.startswith("/consultar"):
            parts = question.split(maxsplit=2)

            if len(parts) != 3:
                print("Use: /consultar arquivo.txt pergunta")
                continue

            source = parts[1]
            content = load_document(source)

            prompt = (
                f"Documento: {source}\n"
                f"Conteúdo de referência:\n{content}\n\n"
                f"Pergunta: {parts[2]}"
            )

        response = chat(
            model=MODEL,
            messages=messages + [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        answer = response.message.content

        messages.append({
            "role": "user",
            "content": question
        })

        messages.append({
            "role": "assistant",
            "content": answer
        })

        print(f"\nPD_AI > {answer}")

        if source:
            print(f"\nDocumento consultado: {source}")

    except Exception as error:
        print(f"Erro: {error}")
