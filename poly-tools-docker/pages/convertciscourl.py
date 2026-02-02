#!/usr/bin/env python3

import re

import common
import streamlit as st


def update():
    try:
        url = st.session_state.url1
        pattern = re.compile(r"https://community.cisco.com/t5/.*?/.*?/[a-z]a-p/.*")
        is_match = pattern.match(url)
        if is_match:
            index1 = len("https://community.cisco.com/t5/")
            index2 = url.find("/", index1)
            index3 = url.find("/", index2 + 1)
            st.session_state.url2 = url
            st.session_state.url3 = url[0:index1] + "-/-" + url[index3:]
        else:
            st.session_state.url2 = ""
            st.session_state.url3 = ""
    except Exception:
        st.session_state.url1 = ""
        st.session_state.url2 = ""
        st.session_state.url3 = ""


def update_reset():
    st.session_state.url1 = ""
    st.session_state.url2 = ""
    st.session_state.url3 = ""


def main():
    # Session State
    if "url1" not in st.session_state:
        st.session_state.url1 = ""
    if "url2" not in st.session_state:
        st.session_state.url2 = ""
    if "url3" not in st.session_state:
        st.session_state.url3 = ""

    # Body
    st.button(label="Reset", on_click=update_reset)
    st.text_input(
        label="Enter the URL of the Cisco Community page.",
        key="url1",
        on_change=update,
    )
    st.write("Original URL:")
    st.text_area(
        label="-",
        label_visibility="collapsed",
        key="url2",
        height=200,
        disabled=True,
    )
    st.write("Converted URL:")
    st.code(st.session_state.url3, language="uri", line_numbers=False)


if __name__ == "__main__":
    common.style()
    main()
