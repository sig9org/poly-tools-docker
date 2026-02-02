#!/usr/bin/env python3

import datetime

import common
import streamlit as st


def update():
    pass


def main():
    # Session State
    if "ubuntu22id" not in st.session_state:
        st.session_state.ubuntu22id = ""

    # Body
    today = datetime.datetime.now()
    d = st.date_input(
        "Select your vacation for next year",
        value=today,
        key="rdate",
        format="YYYY/MM/DD",
        on_change=update,
        label_visibility="collapsed",
    )
    dt = st.session_state.rdate
    mlist = [
        "Jan.",
        "Feb.",
        "Mar.",
        "Apr.",
        "May",
        "June",
        "July",
        "Aug.",
        "Sept.",
        "Oct.",
        "Nov.",
        "Dec.",
    ]
    month = mlist[dt.month - 1]
    yyyy = dt.year
    mm = f"{dt.month:02}"
    dd = f"{dt.day:02}"
    markdown0 = f"""
            |Item        |Ubuntu22                     |Ubuntu24                                   |
            |------------|-----------------------------|-------------------------------------------|
            |ID          |`ubuntu-22-04-{yyyy}{mm}{dd}`|`ubuntu-24-04-{yyyy}{mm}{dd}`              |
            |Label       |`Ubuntu 22.04 - {dd} {month} {yyyy}`|`Ubuntu 24.04 - {dd} {month} {yyyy}`|
            |Description |`Ubuntu 22.04 - {dd} {month} {yyyy}`|`Ubuntu 24.04 - {dd} {month} {yyyy}`|
    """
    st.markdown(markdown0, unsafe_allow_html=True)


if __name__ == "__main__":
    common.style()
    main()
