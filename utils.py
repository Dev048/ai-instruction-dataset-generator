import json

def save_dataset(dataset, filename="dataset.json"):

    with open(filename, "w") as f:
        json.dump(dataset, f, indent=2)