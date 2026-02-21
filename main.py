import os
import numpy as np
import wikipediaapi
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
EMBEDDING_MODEL = "text-embedding-3-small"
EMBEDDING_DIM = 1536


def get_wikipedia_page(name):
    # Proper user agent — REQUIRED
    wiki = wikipediaapi.Wikipedia(
        user_agent="PScore/1.0 (belojom132@bitoini.com)", language="en"
    )

    page = wiki.page(name)

    if not page.exists():
        return None

    # return {
    #     "title": page.title,
    #     # "url": page.fullurl,
    #     "summary": page.summary[:1000],  # first 1000 chars
    # }
    return f"{page.title} - {page.summary}"


def cosine_similarity(vec1, vec2):
    return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))


def pedo_score(a: str, b: str):
    response_a = client.embeddings.create(input=a.strip(), model=EMBEDDING_MODEL)
    embedding_a = np.array(response_a.data[0].embedding)

    response_b = client.embeddings.create(input=b.strip(), model=EMBEDDING_MODEL)
    embedding_b = np.array(response_b.data[0].embedding)

    score = cosine_similarity(embedding_a, embedding_b)
    res = "IDK"
    if score < 0.065:
        res = "Not a Pedo"
    elif score < 0.105:
        res = "Likely not a Pedo"
    elif score < 0.155:
        res = "Likely a Pedo"
    elif score < 0.25:
        res = "Certified Pedo"
    else:
        res = "Kind of Pedo's"
    return res


if __name__ == "__main__":
    import sys

    name = str(sys.argv[1])

    # comp = "pedophilia, in conventional usage, a psychosexual disorder, generally affecting adults, characterized by sexual interest in prepubescent children or attempts to engage in sexual acts with prepubescent children."
    comp = "pedophile"

    query = get_wikipedia_page(name)
    if "polish" in query.casefold():
        print("1.0")
    # print("Query is: ", query)
    else:
        print(pedo_score(query, comp))
