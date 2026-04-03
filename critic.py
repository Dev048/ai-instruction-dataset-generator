from llm_client import chat

def evaluate_example(example):

    prompt = f"""
Evaluate this training example.

Instruction:
{example["instruction"]}

Response:
{example["response"]}

Return ONLY:

GOOD
or
BAD
"""

    verdict = chat(prompt, temperature=0)

    return verdict.strip()