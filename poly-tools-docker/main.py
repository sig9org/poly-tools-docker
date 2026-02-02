#!/usr/bin/env python3

import common
import streamlit as st


def main():
    if st.button("Home"):
        st.switch_page("main.py")
    if st.button("Cisco Community URL Converter"):
        st.switch_page("pages/convertciscourl.py")
    if st.button("EIGRP Metric Calculator"):
        st.switch_page("pages/eigrpcalc.py")
    if st.button("IP Calculator"):
        st.switch_page("pages/ipcalc.py")
    if st.button("JSON Formatter"):
        st.switch_page("pages/jsonformatter.py")
    if st.button("ThousandEyes Unit Calculator"):
        st.switch_page("pages/teunitcalc.py")
    if st.button("Ubuntu Image Definition for CML"):
        st.switch_page("pages/ubuntuimg.py")
    if st.button("zxcvbn Checker"):
        st.switch_page("pages/zxcvbn.py")


if __name__ == "__main__":
    common.style()
    main()
