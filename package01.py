import ollama
from ollama import ChatResponse

response: ChatResponse = ollama.chat(
  model="llama3.2:1b",
  messages=[
    {
      'role': 'user',
      'content':  "What is Python?",
    },
  ],
)
print(response['message']['content'])
# or access fields directly from the response object
print(response.message.content)


# 1. Afficher le contenu de la réponse
print(________________________)

# 2. Afficher le nom du modèle
print(________________________)

# 3. Afficher le rôle de l'assistant
print(________________________)

# 4. Afficher le nombre de tokens générés
print(________________________)

# 5. Afficher la durée totale de génération
print(________________________)

# response.message.role
# response.total_duration
# response.message.content
# response.eval_count
# response.model