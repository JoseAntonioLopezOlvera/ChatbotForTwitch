import requests

def preguntar_ollama(modelo, pregunta, max_tokens=100):
    url = "http://localhost:11434/v1/chat/completions"
    headers = {"Content-Type": "application/json"}

    # Aquí agrego la instrucción que "la jaiba" es un apodo de un amigo
    system_prompt = (
        "Eres un asistente que responde en español, de forma clara y concisa. "
    )

    data = {
        "model": modelo,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": pregunta}
        ],
        "max_tokens": max_tokens,
        "temperature": 0.5
    }

    response = requests.post(url, json=data, headers=headers)
    response.raise_for_status()
    respuesta = response.json()
    return respuesta['choices'][0]['message']['content']

if __name__ == "__main__":
    modelo = "llama2:latest"
    while True:
        pregunta = input("Pregunta: ")
        if pregunta.lower() in ["salir", "exit"]:
            break
        try:
            respuesta = preguntar_ollama(modelo, pregunta, max_tokens=100)
            print("\n🤖:", respuesta.strip(), "\n")
        except Exception as e:
            print("Error al consultar Ollama:", e)
