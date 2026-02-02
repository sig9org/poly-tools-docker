#!/usr/bin/env python3


import common
import streamlit as st


def update():
    try:
        k1 = int(st.session_state.k1)
        k2 = int(st.session_state.k2)
        k3 = int(st.session_state.k3)
        k4 = int(st.session_state.k4)
        k5 = int(st.session_state.k5)
        k6 = int(st.session_state.k6)

        bandwidth = 10000000 / int(st.session_state.bandwidth)
        load = int(st.session_state.load)
        delay = int(st.session_state.delay)
        reliability = int(st.session_state.reliability)

        throughput = 65536 * 10000000 / int(st.session_state.bandwidth)
        latency = 65536 * int(st.session_state.latency) / 1000000
        extattr = int(st.session_state.extattr)
        ribscale = int(st.session_state.ribscale)

        # Classic metric
        c_value1 = k1 * bandwidth
        c_value2 = (k2 * bandwidth) / (256 - load)
        c_value3 = k3 * (delay / 10)
        if k4 == 0 and k5 == 0:
            c_value4 = 1
        else:
            c_value4 = k5 / (reliability + k4)
        classic_metric = 256 * (c_value1 + c_value2 + c_value3) * c_value4
        st.session_state.classic_metric = str(classic_metric)

        # Named metric
        n_value1 = k1 * throughput
        n_value2 = (k2 * throughput) / (256 - load)
        n_value3 = k3 * latency
        n_value4 = k6 * extattr
        if k4 == 0 and k5 == 0:
            n_value5 = 1
        else:
            n_value5 = k5 / (reliability + k4)
        named_metric = (n_value1 + n_value2 + n_value3 + n_value4) * n_value5
        st.session_state.named_metric = str(named_metric)
        st.session_state.named_metric_rtable = str(named_metric / ribscale)
    except Exception:
        st.session_state.classic_metric = "Error"
        st.session_state.named_metric = "Error"
        st.session_state.named_metric_rtable = "Error"


def update_microsec():
    try:
        st.session_state.latency = st.session_state.delay * 1000000
        update()
    except:
        st.session_state.classic_metric = "Error"
        st.session_state.named_metric = "Error"


def update_picosec():
    try:
        st.session_state.delay = st.session_state.latency / 1000000
        update()
    except:
        st.session_state.classic_metric = "Error"
        st.session_state.named_metric = "Error"


def reset_values():
    st.session_state.k1 = 1
    st.session_state.k2 = 0
    st.session_state.k3 = 1
    st.session_state.k4 = 0
    st.session_state.k5 = 0
    st.session_state.k6 = 0
    st.session_state.bandwidth = 1000000
    st.session_state.load = 1
    st.session_state.reliability = 255
    st.session_state.extattr = 0
    st.session_state.ribscale = 128
    st.session_state.delay = 10
    st.session_state.latency = 10000000
    update()


def set_bw_and_delay(bandwidth: int, delay: int):
    st.session_state.bandwidth = bandwidth
    st.session_state.delay = delay
    st.session_state.latency = delay * 1000000
    update()


def button_10g():
    set_bw_and_delay(bandwidth=10000000, delay=10)


def button_1g():
    set_bw_and_delay(bandwidth=1000000, delay=10)


def button_100m():
    set_bw_and_delay(bandwidth=100000, delay=100)


def button_10m():
    set_bw_and_delay(bandwidth=10000, delay=1000)


def button_t1():
    set_bw_and_delay(bandwidth=1544, delay=20000)


def button_serial():
    set_bw_and_delay(bandwidth=64, delay=20000)


def main():
    # CSS
    st.markdown(
        """
    <style>
    row-widget stSelectbox {
        font-size: 2rem !important;
    }
    textarea {
        height: 15em;
    }
    .katex-html {
        text-align: left;
    }
    </style>
    """,
        unsafe_allow_html=True,
    )
    # Session State
    if "k1" not in st.session_state:
        st.session_state.k1 = 1
    if "k2" not in st.session_state:
        st.session_state.k2 = 0
    if "k3" not in st.session_state:
        st.session_state.k3 = 1
    if "k4" not in st.session_state:
        st.session_state.k4 = 0
    if "k5" not in st.session_state:
        st.session_state.k5 = 0
    if "k6" not in st.session_state:
        st.session_state.k6 = 0

    if "bandwidth" not in st.session_state:
        st.session_state.bandwidth = 1000000
    if "load" not in st.session_state:
        st.session_state.load = 1
    if "reliability" not in st.session_state:
        st.session_state.reliability = 255
    if "extattr" not in st.session_state:
        st.session_state.extattr = 0
    if "ribscale" not in st.session_state:
        st.session_state.ribscale = 128
    if "delay" not in st.session_state:
        st.session_state.delay = 10
    if "latency" not in st.session_state:
        st.session_state.latency = 10000000

    col1 = st.columns((1, 1, 2))
    with col1[0]:
        st.button(label="Calculate", on_click=update)
    with col1[1]:
        st.button(label="Reset Values", on_click=reset_values)
    with col1[2]:
        pass

    col2 = st.columns((1, 1))
    with col2[0]:
        st.text_input(
            label="Classic Mode Metric",
            key="classic_metric",
            disabled=True,
        )
    with col2[1]:
        pass

    col3 = st.columns((1, 1))
    with col3[0]:
        st.text_input(
            label="Named Mode Metric",
            key="named_metric",
            disabled=True,
        )
    with col3[1]:
        st.text_input(
            label="Named Mode Metric (Routing Table)",
            key="named_metric_rtable",
            disabled=True,
        )

    col4 = st.columns((1, 1, 1, 1, 1, 1))
    with col4[0]:
        st.number_input(
            label="K1", key="k1", min_value=0, max_value=255, step=1, on_change=update
        )
    with col4[1]:
        st.number_input(
            label="K2", key="k2", min_value=0, max_value=255, step=1, on_change=update
        )
    with col4[2]:
        st.number_input(
            label="K3", key="k3", min_value=0, max_value=255, step=1, on_change=update
        )
    with col4[3]:
        st.number_input(
            label="K4", key="k4", min_value=0, max_value=255, step=1, on_change=update
        )
    with col4[4]:
        st.number_input(
            label="K5", key="k5", min_value=0, max_value=255, step=1, on_change=update
        )
    with col4[5]:
        st.number_input(
            label="K6", key="k6", min_value=0, max_value=255, step=1, on_change=update
        )

    col5 = st.columns((3, 2, 2))
    with col5[0]:
        st.number_input(
            label="Bandwidth / Throughput (Kbps)",
            key="bandwidth",
            min_value=1,
            max_value=200000000,
            step=1,
            on_change=update,
        )
    with col5[1]:
        st.number_input(
            label="Load",
            key="load",
            min_value=1,
            max_value=255,
            step=1,
            on_change=update,
        )
    with col5[2]:
        st.number_input(
            label="Reliability",
            key="reliability",
            min_value=1,
            max_value=255,
            step=1,
            on_change=update,
        )

    col6 = st.columns((1, 1))
    with col6[0]:
        st.number_input(
            label="Delay (microsec)",
            key="delay",
            min_value=1,
            step=10,
            on_change=update_microsec,
        )
    with col6[1]:
        st.number_input(
            label="Latency (picosec)",
            key="latency",
            min_value=1,
            step=10000000,
            on_change=update_picosec,
        )

    col7 = st.columns((1, 1))
    with col7[0]:
        st.number_input(
            label="Extended Attributes",
            key="extattr",
            min_value=0,
            step=1,
            on_change=update_picosec,
        )
    with col7[1]:
        st.number_input(
            label="Rib Scale",
            key="ribscale",
            min_value=1,
            max_value=255,
            step=1,
            on_change=update,
        )

    col8 = st.columns((1, 1, 1, 1, 1, 1))
    with col8[0]:
        st.button(label="10G", on_click=button_10g)
    with col8[1]:
        st.button(label="1G", on_click=button_1g)
    with col8[2]:
        st.button(label="100M", on_click=button_100m)
    with col8[3]:
        st.button(label="10M", on_click=button_10m)
    with col8[4]:
        st.button(label="T1", on_click=button_t1)
    with col8[5]:
        st.button(label="Serial", on_click=button_serial)


if __name__ == "__main__":
    common.style()
    main()
