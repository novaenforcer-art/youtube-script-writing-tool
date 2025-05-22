import streamlit as st
from utils import generate_script

import utils.transport
import utils.session
if 'API_key' not in st.session_state:
    st.session_state['API_key'] = ""

st.title("Youtube Script Writing Tool")

#sidebar
st.sidebar.title("Enter API key:")
st.session_state['API_key'] = st.sidebar.text_input("API Key", type="password", value=st.session_state['API_key'])

prompt = st.text_input("Please provide the topic of the video:",key="prompt")
video_length = st.text_input("Please provide the video length in minutes:",key="video_length")
creativity = st.slider("Words limit:",0.0,1.0,0.2,step=0.1)

submit = st.button("Generate Script")

if submit:
    if st.session_state['API_key']:
        search_result, title, script = generate_script(prompt, video_length, creativity, st.session_state['API_key'])
        st.success("Hope you like this script!")

        st.subheader("Title!")
        st.write(title)

        st.subheader("Script!")
        st.write(script)

        st.subheader("Check out - DuckDuckGo Search!")
        with st.expander("DuckDuckGo Search"):
            st.info(search_result)
    else:
        st.error("Please enter your API key to use the app.")


