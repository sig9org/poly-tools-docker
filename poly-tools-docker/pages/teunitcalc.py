#!/usr/bin/env python3


import common
import streamlit as st


def calc_unit(
    milliunit: float, interval: str, cagent: str, eagent: str, test: str
) -> int:
    _interval = int(interval)
    _cagent = int(cagent)
    _eagent = int(eagent) * 0.5
    _test = int(test)

    sum1 = milliunit * (60 / _interval) * 24 * 31 * _test / 1000
    return round(sum1 * _cagent) + round(sum1 * _eagent)


def update():
    t1_result = calc_unit(
        int(st.session_state.t1_srv) * 5,
        int(st.session_state.t1_interval),
        int(st.session_state.t1_cagent),
        int(st.session_state.t1_eagent),
        int(st.session_state.t1_test),
    )
    st.session_state.t1_unit = str(t1_result)

    t2_result = calc_unit(
        5,
        int(st.session_state.t2_interval),
        int(st.session_state.t2_cagent),
        int(st.session_state.t2_eagent),
        int(st.session_state.t2_test),
    )
    st.session_state.t2_unit = str(t2_result)

    t3_result = calc_unit(
        5,
        int(st.session_state.t3_interval),
        int(st.session_state.t3_cagent),
        int(st.session_state.t3_eagent),
        int(st.session_state.t3_test),
    )
    st.session_state.t3_unit = str(t3_result)

    t4_result = calc_unit(
        5,
        int(st.session_state.t4_interval),
        int(st.session_state.t4_cagent),
        int(st.session_state.t4_eagent),
        int(st.session_state.t4_test),
    )
    st.session_state.t4_unit = str(t4_result)

    t5_result = calc_unit(
        int(st.session_state.t5_timeout),
        int(st.session_state.t5_interval),
        int(st.session_state.t5_cagent),
        int(st.session_state.t5_eagent),
        int(st.session_state.t5_test),
    )
    st.session_state.t5_unit = str(t5_result)

    t6_result = calc_unit(
        int(st.session_state.t6_timeout),
        int(st.session_state.t6_interval),
        int(st.session_state.t6_cagent),
        int(st.session_state.t6_eagent),
        int(st.session_state.t6_test),
    )
    st.session_state.t6_unit = str(t6_result)

    t7_result = calc_unit(
        int(st.session_state.t7_timeout),
        int(st.session_state.t7_interval),
        int(st.session_state.t7_cagent),
        int(st.session_state.t7_eagent),
        int(st.session_state.t7_test),
    )
    st.session_state.t7_unit = str(t7_result)

    t8_result = calc_unit(
        int(st.session_state.t8_timeout),
        int(st.session_state.t8_interval),
        int(st.session_state.t8_cagent),
        int(st.session_state.t8_eagent),
        int(st.session_state.t8_test),
    )
    st.session_state.t8_unit = str(t8_result)

    t9_result = calc_unit(
        int(st.session_state.t9_timeout),
        int(st.session_state.t9_interval),
        int(st.session_state.t9_cagent),
        int(st.session_state.t9_eagent),
        int(st.session_state.t9_test),
    )
    st.session_state.t9_unit = str(t9_result)

    st.session_state.total_units = str(
        t1_result
        + t2_result
        + t3_result
        + t4_result
        + t5_result
        + t6_result
        + t7_result
        + t8_result
        + t9_result
    )


def reset_values():
    st.session_state.t1_interval = "2"
    st.session_state.t1_srv = 1
    st.session_state.t1_cagent = 0
    st.session_state.t1_eagent = 0
    st.session_state.t1_test = 1
    st.session_state.t2_interval = "2"
    st.session_state.t2_cagent = 0
    st.session_state.t2_eagent = 0
    st.session_state.t2_test = 1
    st.session_state.t3_interval = "2"
    st.session_state.t3_cagent = 0
    st.session_state.t3_eagent = 0
    st.session_state.t3_test = 1
    st.session_state.t4_interval = "2"
    st.session_state.t4_cagent = 0
    st.session_state.t4_eagent = 0
    st.session_state.t4_test = 1
    st.session_state.t5_interval = "2"
    st.session_state.t5_timeout = 5
    st.session_state.t5_cagent = 0
    st.session_state.t5_eagent = 0
    st.session_state.t5_test = 1
    st.session_state.t6_interval = "2"
    st.session_state.t6_timeout = 10
    st.session_state.t6_cagent = 0
    st.session_state.t6_eagent = 0
    st.session_state.t6_test = 1
    st.session_state.t7_interval = "2"
    st.session_state.t7_timeout = 5
    st.session_state.t7_cagent = 0
    st.session_state.t7_eagent = 0
    st.session_state.t7_test = 1
    st.session_state.t8_interval = "2"
    st.session_state.t8_timeout = 10
    st.session_state.t8_cagent = 0
    st.session_state.t8_eagent = 0
    st.session_state.t8_test = 1
    st.session_state.t9_interval = "5"
    st.session_state.t9_timeout = 30
    st.session_state.t9_cagent = 0
    st.session_state.t9_eagent = 0
    st.session_state.t9_test = 1
    update()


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
    if "total_units" not in st.session_state:
        st.session_state.total_units = "0"

    # DNS Server
    if "t1_interval" not in st.session_state:
        st.session_state.t1_interval = "2"
    if "t1_srv" not in st.session_state:
        st.session_state.t1_srv = 1
    if "t1_cagent" not in st.session_state:
        st.session_state.t1_cagent = 0
    if "t1_eagent" not in st.session_state:
        st.session_state.t1_eagent = 0
    if "t1_test" not in st.session_state:
        st.session_state.t1_test = 1

    # DNS Trace
    if "t2_interval" not in st.session_state:
        st.session_state.t2_interval = "2"
    if "t2_cagent" not in st.session_state:
        st.session_state.t2_cagent = 0
    if "t2_eagent" not in st.session_state:
        st.session_state.t2_eagent = 0
    if "t2_test" not in st.session_state:
        st.session_state.t2_test = 1

    # DNSSEC
    if "t3_interval" not in st.session_state:
        st.session_state.t3_interval = "2"
    if "t3_cagent" not in st.session_state:
        st.session_state.t3_cagent = 0
    if "t3_eagent" not in st.session_state:
        st.session_state.t3_eagent = 0
    if "t3_test" not in st.session_state:
        st.session_state.t3_test = 1

    # Network - Agent to Server
    if "t4_interval" not in st.session_state:
        st.session_state.t4_interval = "2"
    if "t4_cagent" not in st.session_state:
        st.session_state.t4_cagent = 0
    if "t4_eagent" not in st.session_state:
        st.session_state.t4_eagent = 0
    if "t4_test" not in st.session_state:
        st.session_state.t4_test = 1

    # Web - API
    if "t5_interval" not in st.session_state:
        st.session_state.t5_interval = "2"
    if "t5_timeout" not in st.session_state:
        st.session_state.t5_timeout = 5
    if "t5_cagent" not in st.session_state:
        st.session_state.t5_cagent = 0
    if "t5_eagent" not in st.session_state:
        st.session_state.t5_eagent = 0
    if "t5_test" not in st.session_state:
        st.session_state.t5_test = 1

    # Web - FTP Server
    if "t6_interval" not in st.session_state:
        st.session_state.t6_interval = "2"
    if "t6_timeout" not in st.session_state:
        st.session_state.t6_timeout = 10
    if "t6_cagent" not in st.session_state:
        st.session_state.t6_cagent = 0
    if "t6_eagent" not in st.session_state:
        st.session_state.t6_eagent = 0
    if "t6_test" not in st.session_state:
        st.session_state.t6_test = 1

    # Web - HTTP Server
    if "t7_interval" not in st.session_state:
        st.session_state.t7_interval = "2"
    if "t7_timeout" not in st.session_state:
        st.session_state.t7_timeout = 5
    if "t7_cagent" not in st.session_state:
        st.session_state.t7_cagent = 0
    if "t7_eagent" not in st.session_state:
        st.session_state.t7_eagent = 0
    if "t7_test" not in st.session_state:
        st.session_state.t7_test = 1

    # Web - Page Load
    if "t8_interval" not in st.session_state:
        st.session_state.t8_interval = "2"
    if "t8_timeout" not in st.session_state:
        st.session_state.t8_timeout = 10
    if "t8_cagent" not in st.session_state:
        st.session_state.t8_cagent = 0
    if "t8_eagent" not in st.session_state:
        st.session_state.t8_eagent = 0
    if "t8_test" not in st.session_state:
        st.session_state.t8_test = 1

    # Web - Transaction
    if "t9_interval" not in st.session_state:
        st.session_state.t9_interval = "5"
    if "t9_timeout" not in st.session_state:
        st.session_state.t9_timeout = 30
    if "t9_cagent" not in st.session_state:
        st.session_state.t9_cagent = 0
    if "t9_eagent" not in st.session_state:
        st.session_state.t9_eagent = 0
    if "t9_test" not in st.session_state:
        st.session_state.t9_test = 1

    col0 = st.columns((1, 1))
    with col0[0]:
        st.button(label="Reset", on_click=reset_values)
    with col0[1]:
        st.text_input(
            label="Total Units",
            key="total_units",
            disabled=True,
        )

    st.write("---")
    st.write("DNS Server")
    col1 = st.columns((1, 1, 1, 1, 1, 1))
    with col1[0]:
        st.selectbox(
            label="Interval",
            index=1,
            key="t1_interval",
            options=("1", "2", "5", "10", "15", "30", "60"),
            on_change=update,
        )
    with col1[1]:
        st.number_input(
            label="Servers",
            key="t1_srv",
            min_value=1,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col1[2]:
        st.number_input(
            label="CAgent",
            key="t1_cagent",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col1[3]:
        st.number_input(
            label="EAgent",
            key="t1_eagent",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col1[4]:
        st.number_input(
            label="Tests",
            key="t1_test",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col1[5]:
        st.text_input(
            label="Unit",
            key="t1_unit",
            disabled=True,
        )

    st.write("---")
    st.write("DNS Trace")
    col2 = st.columns((1, 1, 1, 1, 1, 1))
    with col2[0]:
        st.selectbox(
            label="Interval",
            index=1,
            key="t2_interval",
            options=("1", "2", "5", "10", "15", "30", "60"),
            on_change=update,
        )
    with col2[1]:
        pass
    with col2[2]:
        st.number_input(
            label="CAgent",
            key="t2_cagent",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col2[3]:
        st.number_input(
            label="EAgent",
            key="t2_eagent",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col2[4]:
        st.number_input(
            label="Tests",
            key="t2_test",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col2[5]:
        st.text_input(
            label="Unit",
            key="t2_unit",
            disabled=True,
        )

    st.write("---")
    st.write("DNSSEC")
    col3 = st.columns((1, 1, 1, 1, 1, 1))
    with col3[0]:
        st.selectbox(
            label="Interval",
            index=1,
            key="t3_interval",
            options=("1", "2", "5", "10", "15", "30", "60"),
            on_change=update,
        )
    with col3[1]:
        pass
    with col3[2]:
        st.number_input(
            label="CAgent",
            key="t3_cagent",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col3[3]:
        st.number_input(
            label="EAgent",
            key="t3_eagent",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col3[4]:
        st.number_input(
            label="Tests",
            key="t3_test",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col3[5]:
        st.text_input(
            label="Unit",
            key="t3_unit",
            disabled=True,
        )

    st.write("---")
    st.write("Network - Agent to Server")
    col4 = st.columns((1, 1, 1, 1, 1, 1))
    with col4[0]:
        st.selectbox(
            label="Interval",
            index=1,
            key="t4_interval",
            options=("1", "2", "5", "10", "15", "30", "60"),
            on_change=update,
        )
    with col4[1]:
        pass
    with col4[2]:
        st.number_input(
            label="CAgent",
            key="t4_cagent",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col4[3]:
        st.number_input(
            label="EAgent",
            key="t4_eagent",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col4[4]:
        st.number_input(
            label="Tests",
            key="t4_test",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col4[5]:
        st.text_input(
            label="Unit",
            key="t4_unit",
            disabled=True,
        )

    st.write("---")
    st.write("Web - API")
    col5 = st.columns((1, 1, 1, 1, 1, 1))
    with col5[0]:
        st.selectbox(
            label="Interval",
            index=1,
            key="t5_interval",
            options=("1", "2", "5", "10", "15", "30", "60"),
            on_change=update,
        )
    with col5[1]:
        st.number_input(
            label="Timeouts",
            key="t5_timeout",
            min_value=5,
            max_value=60,
            step=1,
            on_change=update,
        )
    with col5[2]:
        st.number_input(
            label="CAgent",
            key="t5_cagent",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col5[3]:
        st.number_input(
            label="EAgent",
            key="t5_eagent",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col5[4]:
        st.number_input(
            label="Tests",
            key="t5_test",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col5[5]:
        st.text_input(
            label="Unit",
            key="t5_unit",
            disabled=True,
        )

    st.write("---")
    st.write("Web - FTP Server")
    col6 = st.columns((1, 1, 1, 1, 1, 1))
    with col6[0]:
        st.selectbox(
            label="Interval",
            index=1,
            key="t6_interval",
            options=("1", "2", "5", "10", "15", "30", "60"),
            on_change=update,
        )
    with col6[1]:
        st.number_input(
            label="Timeouts",
            key="t6_timeout",
            min_value=5,
            max_value=60,
            step=1,
            on_change=update,
        )
    with col6[2]:
        st.number_input(
            label="CAgent",
            key="t6_cagent",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col6[3]:
        st.number_input(
            label="EAgent",
            key="t6_eagent",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col6[4]:
        st.number_input(
            label="Tests",
            key="t6_test",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col6[5]:
        st.text_input(
            label="Unit",
            key="t6_unit",
            disabled=True,
        )

    st.write("---")
    st.write("Web - HTTP Server")
    col7 = st.columns((1, 1, 1, 1, 1, 1))
    with col7[0]:
        st.selectbox(
            label="Interval",
            index=1,
            key="t7_interval",
            options=("1", "2", "5", "10", "15", "30", "60"),
            on_change=update,
        )
    with col7[1]:
        st.number_input(
            label="Timeouts",
            key="t7_timeout",
            min_value=5,
            max_value=60,
            step=1,
            on_change=update,
        )
    with col7[2]:
        st.number_input(
            label="CAgent",
            key="t7_cagent",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col7[3]:
        st.number_input(
            label="EAgent",
            key="t7_eagent",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col7[4]:
        st.number_input(
            label="Tests",
            key="t7_test",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col7[5]:
        st.text_input(
            label="Unit",
            key="t7_unit",
            disabled=True,
        )

    st.write("---")
    st.write("Web - Page Load")
    col8 = st.columns((1, 1, 1, 1, 1, 1))
    with col8[0]:
        st.selectbox(
            label="Interval",
            index=1,
            key="t8_interval",
            options=("1", "2", "5", "10", "15", "30", "60"),
            on_change=update,
        )
    with col8[1]:
        st.number_input(
            label="Timeout",
            key="t8_timeout",
            min_value=5,
            max_value=60,
            step=1,
            on_change=update,
        )
    with col8[2]:
        st.number_input(
            label="CAgent",
            key="t8_cagent",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col8[3]:
        st.number_input(
            label="EAgent",
            key="t8_eagent",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col8[4]:
        st.number_input(
            label="Tests",
            key="t8_test",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col8[5]:
        st.text_input(
            label="Unit",
            key="t8_unit",
            disabled=True,
        )

    st.write("---")
    st.write("Web - Transaction")
    col9 = st.columns((1, 1, 1, 1, 1, 1))
    with col9[0]:
        st.selectbox(
            label="Interval",
            index=1,
            key="t9_interval",
            options=("1", "2", "5", "10", "15", "30", "60"),
            on_change=update,
        )
    with col9[1]:
        st.number_input(
            label="Timeouts",
            key="t9_timeout",
            min_value=5,
            max_value=180,
            step=1,
            on_change=update,
        )
    with col9[2]:
        st.number_input(
            label="CAgent",
            key="t9_cagent",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col9[3]:
        st.number_input(
            label="EAgent",
            key="t9_eagent",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col9[4]:
        st.number_input(
            label="Tests",
            key="t9_test",
            min_value=0,
            max_value=999,
            step=1,
            on_change=update,
        )
    with col9[5]:
        st.text_input(
            label="Unit",
            key="t9_unit",
            disabled=True,
        )


if __name__ == "__main__":
    common.style()
    main()
