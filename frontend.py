import streamlit as st
import configparser, os, time

config = configparser.ConfigParser(interpolation=None)


st.title("ABSA Scraper Tool")
genmodel = st.selectbox(
    "Select a google gen-ai model",
    ["gemini-3.5-flash", "gemini-3.5-flash-lite", "gemini-3.8-flash", "gemini-3.8-flash-lite"]
)
is_on = st.toggle("Dynamic AI Section Indexing", value=False)

length = st.text_input("How long would you like the reviews to go back to (months)?", placeholder="12")
name = st.text_input("What will we title this run? (lowercase and no spaces)", placeholder="generic_resturant_test")

if "urls" not in st.session_state:
    st.session_state.urls = []

def add_url():
    if st.session_state.url_box:
        st.session_state.urls.append(st.session_state.url_box)
        st.session_state.url_box = ""
    time.sleep(0.3)


st.text_input("Paste URL and press Enter:", key="url_box", on_change=add_url)
st.write(st.session_state.urls)

if st.button("Deploy"):
    config["settings"] = {
        "aimodel": genmodel,
        "reviewlength": length,
        "aiindexing": is_on,
        "urls": st.session_state.urls,
        "name": name
    }
    with open("Data/settings.txt", "w") as file:
        config.write(file)
    st.success("Settings saved! Closing UI and starting process...")
    time.sleep(1)
    os._exit(0)
