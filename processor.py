from categorizer import getcategory
from setfit import AbsaModel
import os, sqlite3, pandas as pd, configparser
from google import genai
from pathlib import Path

settings = configparser.ConfigParser(interpolation=None)
settings.read(Path('C:\\Users\\Joseph\\Documents\\ABSAScraper\\Data\\settings.ini'))

access_token = os.getenv("HF_token_key")
genaikey = os.getenv("genai_key")

model = AbsaModel.from_pretrained(
    "tomaarsen/setfit-absa-bge-small-en-v1.5-restaurants-aspect",
    "tomaarsen/setfit-absa-bge-small-en-v1.5-restaurants-polarity",
    token=access_token,
)
con = sqlite3.connect(r"C:\Users\Joseph\Documents\ABSAScraper\ABSA.db")
cur = con.cursor()

reviews = pd.read_sql("SELECT review FROM rawdata", con)

rows = reviews["review"].tolist()
preds = model.predict(rows)

for review_text, pred in zip(rows, preds):
    for item in pred:
        if item["polarity"] != "neutral":
            cur.execute(
                "INSERT INTO workingdata (review, section, scores, item) VALUES (?, ?, ?, ?)",
                (review_text, getcategory(item["span"], review_text), item["polarity"], item["span"])
            )

con.commit()

df = pd.read_sql("SELECT section, item, review, scores FROM workingdata", con)

genaidict = {
    section: list(zip(group["review"], group["scores"]))
    for section, group in df.groupby("section")
}
client = genai.Client(api_key=genaikey)
for section, items in genaidict.items():
    temp = []
    tempscore = []
    for review, score in items:
        if review not in temp:
            if score == "negative":
                tempscore.append(-1)
            elif score == "positive":
                tempscore.append(1)
            else:
                tempscore.append(0)
            temp.append(review)
    interaction = client.interactions.create(
        model=settings['settings']['aimodel'],
        input=f"For all reviews in {temp}, what do people think about {section}",
        system_instruction=(
            "You are a precise summarization assistant. Summarize only the facts "
            "explicitly stated in the provided text. Do not extrapolate, assume, "
            "or add outside information. Keep the tone objective and concise."
            "Do not create bullet points, instead use a simple paragraph format"
            "If there is no mention simply respond with 'null'"
        ),
        generation_config={
            "temperature": 0.2,
        },
    )
    avg = interaction.output_text
    scr = sum(tempscore) / len(tempscore)
    cur.execute(
        "INSERT INTO finaldata (section, averagereview, averagescore) VALUES (?, ?, ?)",
        (section, avg, scr)
    )
    con.commit()

con.close()