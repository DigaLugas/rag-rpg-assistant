import requests

url = "http://localhost:11434/api/generate"

print("Chat com IA (digite 'sair' para encerrar)\n")

while True:
    pergunta = input("Você: ")

    if pergunta.lower() == "sair":
        break

    response = requests.post(
        url,
        json={
            "model": "llama3",
            "prompt": pergunta,
            "stream": False
        }
    )

    resposta = response.json()["response"]

    print("\nIA:", resposta)
    print()