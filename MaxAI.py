import requests
import streamlit as st
st.set_page_config(page_title="Max", page_icon="https://upload.wikimedia.org/wikipedia/commons/0/04/ChatGPT_logo.svg", layout="wide")
st.header("✒️Super-Max - Your Bot Assistant")
server_url = "https://en.wikipedia.org/w/api.php"
st.chat_message("assistant", avatar="https://upload.wikimedia.org/wikipedia/commons/0/04/ChatGPT_logo.svg").write("Hello! I am Super-Max, your bot assistant. How can I help you with fetching nice data from Wikipidea?")
def genai(prompt):
    try:
        search_res = requests.get(server_url, params={
            "action": "query",
            "format": "json",
            "list": "search",
            "srsearch": prompt
        }, timeout=10)
        search_data = search_res.json()
        if not search_data["query"]["search"]:
            return "Sorry, I couldn't find anything relevant."
        pageid = search_data["query"]["search"][0]["pageid"]
        extract_res = requests.get(server_url, params={
            "action": "query",
            "format": "json",
            "prop": "extracts",
            "explaintext": True,
            "exlimit": 1,
            "pageids": pageid
        }, timeout=10)
        extract_data = extract_res.json()
        page = extract_data["query"]["pages"][str(pageid)]
        extract = page.get("extract", "")
        if len(extract.split()) < 100:
            return "Sorry, the article is too short to provide a long response."
        words = extract.split()
        long_response = " ".join(words[:1200])
        return long_response
    except Exception as e:
        return "Hmmm...Network error occurred!!!"

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.chat_message("user", avatar="https://wallpapercave.com/wp/wp9110432.jpg").write(msg["content"])
    else:
        st.chat_message("ai", avatar="https://upload.wikimedia.org/wikipedia/commons/0/04/ChatGPT_logo.svg").write(msg["content"])

if prompt := st.chat_input("Ask me anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user", avatar="https://wallpapercave.com/wp/wp9110432.jpg").write(prompt)
    with st.spinner("Fetching..."):
        response = genai(prompt)
    st.session_state.messages.append({"role": "ai", "content": response})

    st.chat_message("ai", avatar="https://upload.wikimedia.org/wikipedia/commons/0/04/ChatGPT_logo.svg").write(response)
