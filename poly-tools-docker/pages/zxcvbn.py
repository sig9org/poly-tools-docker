#!/usr/bin/env python3


import json

import common
import streamlit as st
from zxcvbn import zxcvbn


def update():
    pass


def json_serial(obj):
    if hasattr(obj, "isoformat"):
        return obj.isoformat()
    else:
        return str(obj)


def main():
    # Session State
    if "username" not in st.session_state:
        st.session_state.username = ""
    if "password" not in st.session_state:
        st.session_state.password = ""
    if "result" not in st.session_state:
        st.session_state.result = ""
    # Body
    st.text_input(
        label="Username",
        key="username",
        on_change=update,
    )
    st.text_input(
        label="Password",
        key="password",
        on_change=update,
    )
    st.write("Result:")
    score = 0
    if st.session_state.username != "" and st.session_state.password != "":
        data = zxcvbn(
            st.session_state.password, user_inputs=[st.session_state.username]
        )
        score = data["score"]
        st.session_state.result = json.dumps(data, indent=2, default=json_serial)
    st.progress(score * 20, text="Score: " + str(score))
    st.code(st.session_state.result, language="json", line_numbers=True)


if __name__ == "__main__":
    common.style()
    main()
