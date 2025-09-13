import json
import os
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# 📁 Cargar o crear base de conocimiento
def load_knowledge(filename="knowledge.json"):
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        return {
            "Hola": "¡Hola! ¿Cómo estás?",
            "¿Cómo estás?": "Estoy bien, gracias. ¿Y tú?",
            "¿De qué te gustaría hablar?": "Podemos hablar de tecnología, ciencia o lo que tú quieras."
        }

def save_knowledge(knowledge, filename="knowledge.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(knowledge, f, indent=4, ensure_ascii=False)

# 🧠 Buscar respuesta más parecida
def find_best_match(user_input, knowledge):
    vectorizer = CountVectorizer().fit_transform(list(knowledge.keys()) + [user_input])
    vectors = vectorizer.toarray()
    similarity = cosine_similarity([vectors[-1]], vectors[:-1])[0]
    best_index = similarity.argmax()
    best_score = similarity[best_index]
    return list(knowledge.items())[best_index] if best_score > 0.5 else None

# 🗣️ Chat principal
def chat():
    print("🤖 Chatbot iniciado. Escribe 'salir' para terminar.\n")
    knowledge = load_knowledge()

    while True:
        user_input = input("Tú: ").strip()
        if user_input.lower() == "salir":
            print("Bot: ¡Hasta luego!")
            break

        match = find_best_match(user_input, knowledge)
        if match:
            print(f"Bot: {match[1]}")
        else:
            print("Bot: No sé cómo responder a eso. ¿Cuál debería ser mi respuesta?")
            new_response = input("Tú (enseña al bot): ").strip()
            if new_response:
                knowledge[user_input] = new_response
                save_knowledge(knowledge)
                print("Bot: ¡Gracias! He aprendido algo nuevo.")

# 🚀 Ejecutar chat
if __name__ == "__main__":
    chat()
