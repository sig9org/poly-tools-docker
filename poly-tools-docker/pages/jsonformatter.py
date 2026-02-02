#!/usr/bin/env python3


import json

import common
import streamlit as st


def update():
    try:
        data = json.loads(st.session_state.data)
        st.session_state.single = (
            json.dumps(data).replace("\\n", "").replace("\\", "").replace("    ", "")
        )
        st.session_state.multi = json.dumps(data, indent=2)
    except Exception:
        st.session_state.singleline = ""
        st.session_state.multilines = ""


def main():
    # Session State
    if "data" not in st.session_state:
        st.session_state.data = ""
    if "single" not in st.session_state:
        st.session_state.single = ""
    if "multi" not in st.session_state:
        st.session_state.multi = ""
    # Body
    st.text_area(
        label="Enter json data.",
        key="data",
        height=320,
        on_change=update,
    )
    st.write("One-line:")
    st.code(st.session_state.single, language="json", line_numbers=False)
    st.write("Multi-lines:")
    st.code(st.session_state.multi, language="json", line_numbers=True)


if __name__ == "__main__":
    common.style()
    main()
