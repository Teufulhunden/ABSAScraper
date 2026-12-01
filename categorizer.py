import json, ollama, getpass
from pathlib import Path
from datetime import datetime

def generate(target, contexttext):
    schema = {
        "type": "object",
        "properties": {
            "category": {
                "type": "string",
                "enum": ["food", "service", "atmosphere", "price"]
            }
        },
        "required": ["category"]
    }

    prompt = f"""Classify the target aspect into the single best category.
Target: "{target}"
Context: "{contexttext}"
"""
    response = ollama.generate(
        model='qwen2.5:7b',
        prompt=prompt,
        format=schema,
        options={'temperature': 0}
    )
    result = json.loads(response.response)
    return result["category"]

target = "parfait"

classpath = Path('C:\\Users\\Joseph\\Documents\\ABSAScraper\\Data\\spanclasses.json')
txtpath = Path('C:\\Users\\Joseph\\Documents\\ABSAScraper\\Data\\changelog.txt')

with open(classpath, "r") as f:
    spanclasses = json.load(f)


def getcategory(item, data, target):
    for category, items in data.items():
        if item in items:
            return category
        else:
            __ = generate(target, contexttext=item)
            spanclasses[__].append(target)
            with open(classpath, "w") as f:
                json.dump(spanclasses, f, indent=4)
            with open(txtpath, "a") as f:
                f.write(f"On {datetime.now().isoformat()} user: {getpass.getuser()} added {target} to {__}\n")
            return __