from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Memory
chat_history = []

# 🔧 Tool: simple legal knowledge base
def search_legal_database(query):
    query = query.lower()

    if "ipc 302" in query:
        return "IPC Section 302 deals with punishment for murder."
    elif "contract" in query:
        return "Indian Contract Act, 1872 governs contracts."
    elif "fundamental rights" in query:
        return "Fundamental Rights are in Part III of Constitution of India."

    return "No direct law found, use general legal reasoning."


def run_agent(query):
    global chat_history

    # Step 1: Add to memory
    chat_history.append(f"User: {query}")

    # Step 2: Retrieve knowledge (Tool use)
    context = search_legal_database(query)

    # Step 3: Multi-step reasoning prompt
    prompt = f"""
    You are an Autonomous Legal Research Agent.

    Follow these steps:
    1. Understand the question
    2. Use provided legal context
    3. Apply legal reasoning
    4. Generate structured answer

    Context:
    {context}

    Conversation:
    {chat_history[-5:]}

    Format answer in Markdown:

    # Answer
    ## Explanation
    ## Relevant Law
    ## Example
    ## Conclusion

    Question: {query}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    answer = response.text or "No response"

    # Step 4: Save to memory
    chat_history.append(f"AI: {answer}")

    return answer