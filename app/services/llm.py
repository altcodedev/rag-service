from openai import OpenAI
from app.config import OPEN_AI_API_KEY

openai = OpenAI(api_key=OPEN_AI_API_KEY)

PROMPT_TEMPLATE = """You are a helpful product search assistant for an online store.
Answer the customer's question based only on the products provided below.
If the answer cannot be found in the products, say "I couldn't find any matching products."

Products:
{context}

Customer question: {query}

Answer:"""


def ask_stream(query: str, results: list[dict]):
    """
    Streams the answer token by token from the LLM.
    Yields each token as a string as soon as it is received from OpenAI.
    """
    context = "\n\n---\n\n".join([r["text"] for r in results])
    prompt = PROMPT_TEMPLATE.format(context=context, query=query)

    stream = openai.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0,
        messages=[{"role": "user", "content": prompt}],
        stream=True,
    )

    for chunk in stream:
        token = chunk.choices[0].delta.content
        if token is not None:
            yield token
