import subprocess, sys, configparser

def getsetting(stt):
    config = configparser.ConfigParser(interpolation=None)
    config.read("settings.txt")
    settings = config["setting"]
    return settings.get(stt)

subprocess.run([sys.executable, "-m", "streamlit", "run", "frontend.py"])

# subprocess.run([sys.executable, "extractor.py", "processor.py", "exporter.py"])