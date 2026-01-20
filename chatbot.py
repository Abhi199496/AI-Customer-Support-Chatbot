# chatbot.py
import openai
from knowledge_base import build_knowledge_base

db = build_knowledge_base()

def get_answer(user_query):
    # Step 1: Search knowledge base
    docs = db.similarity_search(user_query, k=2)
    context = " ".join([doc.page_content for doc in docs])

    # Step 2: Use LLM for response
    prompt = f"""
    You are a helpful customer support agent.
    Context: {context}
    User: {user_query}
    Answer:
    """
    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=prompt,
        max_tokens=150,
        temperature=0.5
    )
    return response.choices[0].text.strip()