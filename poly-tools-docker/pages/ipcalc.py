#!/usr/bin/env python3

import ipaddress

import common
import streamlit as st


def get_wildcard_mask(network_cidr):
    net = ipaddress.ip_network(network_cidr, strict=False)
    max_int = (1 << net.max_prefixlen) - 1
    wildcard_int = max_int - int(net.netmask)
    return str(ipaddress.ip_address(wildcard_int))


def update():
    try:
        ipnw = ipaddress.ip_network(st.session_state.input1, strict=False)
        st.session_state.network_address = ipnw.network_address
        if ipnw.version == 4 and (ipnw.prefixlen == 31 or ipnw.prefixlen == 32):
            st.session_state.first_host = ipnw.network_address
            st.session_state.last_host = ipnw.broadcast_address
        elif ipnw.version == 6 and (ipnw.prefixlen == 127 or ipnw.prefixlen == 128):
            st.session_state.first_host = ipnw.network_address
            st.session_state.last_host = ipnw.broadcast_address
        else:
            st.session_state.first_host = ipnw.network_address + 1
            st.session_state.last_host = ipnw.broadcast_address - 1
        st.session_state.broadcast_address = ipnw.broadcast_address
        st.session_state.num_addresses = ipnw.num_addresses
        st.session_state.prefixlen = ipnw.prefixlen
        st.session_state.netmask = ipnw.netmask
        st.session_state.version = ipnw.version
        st.session_state.is_multicast = ipnw.is_multicast
        st.session_state.is_private = ipnw.is_private
        st.session_state.is_link_local = ipnw.is_link_local
        st.session_state.hostmask = ipnw.hostmask
        st.session_state.wildcard = get_wildcard_mask(ipnw.exploded)
    except Exception:
        st.session_state.network_address = ""
        st.session_state.first_host = ""
        st.session_state.last_host = ""
        st.session_state.broadcast_address = ""
        st.session_state.num_addresses = ""
        st.session_state.prefixlen = ""
        st.session_state.netmask = ""
        st.session_state.wildcard = ""
        st.session_state.hostmask = ""
        st.session_state.version = ""
        st.session_state.is_multicast = False
        st.session_state.is_private = False
        st.session_state.is_link_local = False
        st.session_state.exploded = ""


def main():
    # Session State
    if "version" not in st.session_state:
        st.session_state.version = ""
    if "first_host" not in st.session_state:
        st.session_state.first_host = ""
    if "last_host" not in st.session_state:
        st.session_state.last_host = ""
    if "prefixlen" not in st.session_state:
        st.session_state.prefixlen = ""
    if "netmask" not in st.session_state:
        st.session_state.netmask = ""
    if "wildcard" not in st.session_state:
        st.session_state.wildcard = ""
    if "hostmask" not in st.session_state:
        st.session_state.hostmask = ""
    if "num_addresses" not in st.session_state:
        st.session_state.num_addresses = ""
    if "exploded" not in st.session_state:
        st.session_state.exploded = ""
    if "network_address" not in st.session_state:
        st.session_state.network_address = ""
    if "broadcast_address" not in st.session_state:
        st.session_state.broadcast_address = ""
    if "is_multicast" not in st.session_state:
        st.session_state.is_multicast = ""
    if "is_private" not in st.session_state:
        st.session_state.is_private = ""
    if "is_link_local" not in st.session_state:
        st.session_state.is_link_local = ""
    # Body
    st.text_input(
        label="Enter a value and press enter. (e.g. 192.168.1.0/24, dead:beaf::0/64)",
        key="input1",
        on_change=update,
    )
    is_private = is_link_local = is_multicast = "-"
    if st.session_state.is_private:
        is_private = "Private"
    if st.session_state.is_link_local:
        is_link_local = "LinkLocal"
    if st.session_state.is_multicast:
        is_multicast = "Multicast"
    markdown0 = f"""
            |No.|Item           |Value                       |
            |---|---------------|----------------------------|
            |1 |Network         |{st.session_state.network_address}|
            |2 |First Host      |{st.session_state.first_host}|
            |3 |Last Host       |{st.session_state.last_host}|
            |4 |Broadcast       |{st.session_state.broadcast_address}|
            |5 |Netmask         |{st.session_state.netmask}|
            |6 |Wildcard        |{st.session_state.wildcard}|
            |7 |Prefix Length   |{st.session_state.prefixlen}|
            |8 |Addresses       |{st.session_state.num_addresses}|
            |9 |Version (v4/v6) |{st.session_state.version}|
            |10 |isPrivate      |{is_private}|
            |11|isLinkLocal     |{is_link_local}|
            |12|isMulticast     |{is_multicast}|
            |13|Exploded        |{st.session_state.exploded}|
    """
    st.markdown(markdown0, unsafe_allow_html=True)


if __name__ == "__main__":
    common.style()
    main()
