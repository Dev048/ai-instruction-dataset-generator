import json
from llm_client import chat

seed_topics = [
    "machine learning",
    "deep learning",
    "neural networks",
    "transformers",
    "natural language processing",
    "computer vision",
    "reinforcement learning",
    "robotics",
    "statistics",
    "probability"
]


def expand_topics(topics):

    expanded = set(topics)

    for topic in topics:

        prompt = f"""
Generate 10 subtopics related to:

{topic}

Return ONLY a JSON list.

Example:
["topic1", "topic2", "topic3"]
"""

        text = chat(prompt)

        try:
            new_topics = json.loads(text)

            for t in new_topics:
                expanded.add(t)

        except:
            continue

    return list(expanded)