from pathlib import Path
import json
import random

DATA_DIR = Path("sample_data")
DATA_DIR.mkdir(exist_ok=True)


def generate(n: int = 1000):
    for i in range(n):
        payload = {
            "id": i,
            "value": random.randint(1, 1000)
        }

        with open(DATA_DIR / f"{i}.json", "w") as f:
            json.dump(payload, f)


if __name__ == "__main__":
    generate()
    print("Generated sample JSON files")

