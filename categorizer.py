import json, ollama, getpass, configparser
from pathlib import Path
from datetime import datetime

settings = configparser.ConfigParser(interpolation=None)
settings.read(Path('C:\\Users\\Joseph\\Documents\\ABSAScraper\\Data\\settings.ini'))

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

classpath = Path('C:\\Users\\Joseph\\Documents\\ABSAScraper\\Data\\spanclasses.json')
txtpath = Path('C:\\Users\\Joseph\\Documents\\ABSAScraper\\Data\\changelog.txt')

with open(classpath, "r") as f:
    spanclasses = json.load(f)


def getcategory(span, context=""):
    for category, items in spanclasses.items():
        if span in items:
            return category

    category = generate(span, context)
    spanclasses[category].append(span)

    if settings['settings']['aiindexing'] == True:
        with open(classpath, "w") as f:
            json.dump(spanclasses, f, indent=4)
        with open(txtpath, "a") as f:
            f.write(f"On {datetime.now().isoformat()} user: {getpass.getuser()} added {span} to {category}\n")

    return category