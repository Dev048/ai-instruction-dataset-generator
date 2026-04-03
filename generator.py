import json
from llm_client import chat

def generate_example(topic):

    prompt = f"""
Generate one high quality instruction-response pair.

Topic: {topic}

Return ONLY JSON:

{{
"instruction": "...",
"response": "..."
}}
"""

    text = chat(prompt)

    try:
        return json.loads(text)
    except:
        return None