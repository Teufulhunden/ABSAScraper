import subprocess, sys, time

print("Welcome to ABSA Sentiment Scraper ver. 1")
time.sleep(1)
print("Scraping Data...")
subprocess.run([sys.executable, "extractor.py"])
print("Processing Data, Please do not shut off the program\n"
      "This may take a moment please wait...")
subprocess.run([sys.executable, "processor.py"])
print("Exporting Data to Excel...")
subprocess.run([sys.executable, "exporter.py"])
print("Success!")
