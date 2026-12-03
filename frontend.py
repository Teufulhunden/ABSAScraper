import streamlit as st
import configparser, time, subprocess, sys, os, json, sqlite3
import pandas as pd

config = configparser.ConfigParser(interpolation=None)

texts = ["Food", "Service", "Atmosphere", "Price"]

if "view" not in st.session_state:
    st.session_state.view = "gather"


def dashboardview():
    st.session_state.view = "dashboardview"
    st.session_state.process_done = False


def gatherview():
    st.session_state.view = "gather"


def resultview():
    st.session_state.view = "resultview"


# --- GATHER VIEW ---
if st.session_state.view == "gather":
    st.title("ABSA Scraper Tool Gather")
    genmodel = st.selectbox(
        "Select a google gen-ai model",
        ["gemini-3.5-flash", "gemini-3.5-flash-lite", "gemini-3.8-flash", "gemini-3.8-flash-lite"]
    )
    is_on = st.toggle("Dynamic AI Section Indexing", value=False)
    length = st.text_input("How long would you like the reviews to go back to (months)?", placeholder="6")
    name = st.text_input("What will we title this run? (lowercase and no spaces)", placeholder="generic_resturant_test")

    if "urls" not in st.session_state:
        st.session_state.urls = []


    def add_url():
        if st.session_state.url_box:
            st.session_state.urls.append(st.session_state.url_box)
            st.session_state.url_box = ""


    st.text_input("Paste URL and press Enter:", key="url_box", on_change=add_url)
    st.write(st.session_state.urls)

    if st.button("Deploy"):
        os.makedirs("Data", exist_ok=True)
        config["settings"] = {
            "aimodel": str(genmodel),
            "reviewlength": str(length),
            "aiindexing": str(is_on),
            "urls": json.dumps(st.session_state.urls),
            "name": str(name)
        }
        with open("Data/settings.ini", "w", encoding="utf-8") as file:
            config.write(file)
        st.success("Settings saved! Starting process...")
        time.sleep(1)
        dashboardview()
        st.rerun()

# --- DASHBOARD VIEW ---
elif st.session_state.view == "dashboardview":
    # Removed st.session_state.clear() so 'view' is preserved
    st.title("ABSA Scraper Tool Dashboard")

    if not st.session_state.get("process_done", False):
        with st.spinner("Running extractor, this may take a minute.", show_time=True):
            subprocess.run([sys.executable, "extractor.py"])
        st.success("Extractor complete.")

        with st.spinner("Running processor, this may take a minute.", show_time=True):
            subprocess.run([sys.executable, "processor.py"])
        st.success("Processor complete.")

        st.session_state.process_done = True
        time.sleep(1)  # Brief pause so user sees the success message
        resultview()
        st.rerun()  # Forces immediate transition to resultview

# --- RESULTS VIEW ---
elif st.session_state.view == "resultview":
    # Removed st.session_state.clear() so 'view' and 'step' persist when clicking "Next"
    st.title("ABSA Scraper Tool Results")

    if "step" not in st.session_state:
        st.session_state.step = 0


    def next_text():
        if st.session_state.step < len(texts) - 1:
            st.session_state.step += 1
        else:
            st.session_state.step = 0


    st.write(texts[st.session_state.step])
    st.button("Next", on_click=next_text)

    con = sqlite3.connect(r"C:\Users\Joseph\Documents\ABSAScraper\ABSA.db")
    df = pd.read_sql_query("SELECT section, averagereview, averagescore FROM finaldata", con)
    sf = pd.read_sql_query("SELECT section, review, scores FROM workingdata", con)
    con.close()
    dictt = {
        section: list(zip(group["review"], group["scores"]))
        for section, group in sf.groupby("section")
    }

    if st.session_state.step == 0:
        avg_review = df["averagereview"].iloc[1]
        avg_score = df["averagescore"].iloc[1]
        st.write(f"**The average reviewer thinks:** {avg_review}")
        st.write(f"**The average satisfaction is:** {((avg_score+1)/2)*100}%")
    if st.session_state.step == 1:
        avg_review = df["averagereview"].iloc[3]
        avg_score = df["averagescore"].iloc[3]
        st.write(f"**The average reviewer thinks:** {avg_review}")
        st.write(f"**The average satisfaction is:** {((avg_score+1)/2)*100}%")
    if st.session_state.step == 2:
        avg_review = df["averagereview"].iloc[0]
        avg_score = df["averagescore"].iloc[0]
        st.write(f"**The average reviewer thinks:** {avg_review}")
        st.write(f"**The average satisfaction is:** {((avg_score+1)/2)*100}%")
    if st.session_state.step == 3:
        avg_review = df["averagereview"].iloc[2]
        avg_score = df["averagescore"].iloc[2]
        st.write(f"**The average reviewer thinks:** {avg_review}")
        st.write(f"**The average satisfaction is:** {((avg_score+1)/2)*100}%")

    if st.button("Finish"):
        st.session_state.urls = []
        st.session_state.step = 0
        gatherview()
        st.rerun()
