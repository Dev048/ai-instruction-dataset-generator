import random
import time
from tqdm import tqdm

from topics import seed_topics, expand_topics
from generator import generate_example
from critic import evaluate_example
from utils import save_dataset
from config import TARGET_DATASET_SIZE, RATE_LIMIT_SLEEP

topics = expand_topics(seed_topics)

print("Total topics available:", len(topics))
dataset = []
seen_instructions = set()
topic_counts = {}

def choose_topic():

    if not topic_counts:
        return random.choice(topics)

    weakest_topic = min(topic_counts, key=topic_counts.get)

    if random.random() < 0.6:
        return weakest_topic

    return random.choice(topics)

with tqdm(total=TARGET_DATASET_SIZE) as pbar:

    while len(dataset) < TARGET_DATASET_SIZE:

        topic = choose_topic()
        example = generate_example(topic)

        if not example:
            continue

        instruction = example["instruction"]

        if instruction in seen_instructions:
            continue

        verdict = evaluate_example(example)

        if verdict != "GOOD":
            continue

        seen_instructions.add(instruction)

        dataset.append(example)

        topic_counts[topic] = topic_counts.get(topic, 0) + 1

        pbar.update(1)

        time.sleep(RATE_LIMIT_SLEEP)

save_dataset(dataset)

print("Dataset generation complete")

print("\nTopic Distribution:")

for topic, count in topic_counts.items():
    print(topic, ":", count)