# ABSA Restaurant Insight Scraper

A tool that collects Yelp business reviews and applies Aspect-Based Sentiment Analysis (ABSA) to process information to aid in generating actionable business reports.

> **Status:** Early beta: the program is functional but struggles in some situations (noted below). A frontend was intended to be used, but is now scrapped because it was unnecessary. A frontend still exists in the files and is somewhat usable, but I would not recommend using it. 

## Overview
This project pairs review data and ABSA outputs with business frameworks to turn customer feedback into practical insights.

## Tech Stack
* **Current:** Omkar, SetFit (Hugging Face), Ollama (Qwen 2.5) pandas, SQLite 3, Google GenAI

## Setup
* **Language:** Setup a python virtual environment
* **Module Setup:** In the terminal run: pip install pandas setfit google-genai ollama spacy openpyxl
* **spaCy Setup:** In the terminal run: spacy download en_core_web_lg and spacy download en_core_web_sm
* **Install Ollama:** Download Ollama from the Ollama official website then run ollama pull qwen2.5:7b
* **API Keys:** In system environment variables add omkar_api_key, genai_key, HF_token_key = "INSERT API KEY" with each respective API Key or in extractor.py and processor.py replace the os.getenv with your API keys (WITH UTMOST CAUTION)
* **Settings:** Change 'settings.ini' under data for your what parameters you intend to run. None should be left empty.
  * aimodel = the full Google Gen-AI model you want to run from the Google Official Gen-AI API page
  * reviewlength = amount of months you want to go back
  * aiindexing = True/False (more information below)
  * urls = a list of any amount of yelp business urls you would like to use
  * name = name of the current run
* **Usage:** Run from 'main.py'. After the program is finished it will create 2 excel sheets one with average sentiment across multiple categories and one with all base reviews, the date, and the rating. 

## Requirements & Known Limitations
* **Hardware:** At least 6 GB of VRAM is recommended to run Ollama and Qwen 2.5 locally.
* **Model accuracy:** The current pretrained works well but is weak and should be replaced or trained from scratch.
* **Cost:** Omkar offers strong value for its quality, though API costs can add up during larger runs.
* **Scraping:** Collecting Yelp and Google reviews may be affected by rate limits or platform restrictions.
* **Review Length:** The processor occasionally runs into errors with small runs (20 reviews or less)
* **AI Indexing:** Qwen can make mistakes and append information into the premade JSON in the categorizer, I recommend using the feature with caution, it can be turned on from the settings.ini file in the data folder. When using I recommend checking the 'changelog.txt' file to see any changes it makes to the JSON. 

## Developer Reference Specs
* **GPU:** NVIDIA RTX 3060 Ti (8 GB VRAM)
* **CPU:** AMD Ryzen 5 3600
* **RAM:** 32 GB DDR4

## Credits & Contact
* **Author:** Joseph Walters (University of Houston, as of November 30, 2026)
* **Contact:** waltersjosephprof@gmail.com
