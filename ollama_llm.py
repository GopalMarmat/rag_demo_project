import requests

def llm(rag_prompt):
    url = "http://localhost:11434/api/chat"

    payload = {
        "model": "phi3:mini",
        "messages": [
            {
                "role": "system",
                "content": """You are helpfull support Assistant.
                Generate reponse point wise like below:
                Main Points:
                    1. Sub Points
                    2. Sub Points
                    3. Sub Points
                """
            },
            {
                "role": "user",
                "content": rag_prompt
            }
        ],
        "stream": False,
        "options": {
            "num_predict": 150
        }
    }

    response = requests.post(url, json=payload)
    response.raise_for_status()

    return response.json()["message"]["content"]