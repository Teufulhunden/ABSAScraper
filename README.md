# Business Review ABSA Analyzer

An early-stage tool that collects Yelp and Google business reviews and applies Aspect-Based Sentiment Analysis (ABSA) to generate actionable business reports.

> **Status:** Early development, setup and usage instructions will be added once the core pipeline is functional.

## Overview
This project pairs review data and ABSA outputs with business frameworks to turn customer feedback into practical insights.

## Tech Stack
* **Current:** Omkar, SetFit (Hugging Face), Ollama (Qwen 2.5) pandas, SQLite 3,
* **Planned:** Streamlit, Google GenAI

## Requirements & Known Limitations
* **Hardware:** At least 6 GB of VRAM is recommended to run Ollama and Qwen 2.5 locally.
* **Model accuracy:** The current pretrained model is weak and needs to be replaced or trained from scratch.
* **Cost:** Omkar offers strong value for its quality, though API costs can add up during larger runs.
* **Scraping:** Collecting Yelp and Google reviews may be affected by rate limits or platform restrictions.

## Developer Reference Specs
* **GPU:** NVIDIA RTX 3060 Ti (8 GB VRAM)
* **CPU:** AMD Ryzen 5 3600
* **RAM:** 32 GB DDR4

## Credits & Contact
* **Author:** Joseph Walters (University of Houston, as of November 30, 2026)
* **Contact:** waltersjosephprof@gmail.com
