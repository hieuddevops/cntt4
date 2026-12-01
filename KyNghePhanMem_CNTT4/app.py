"""Phần mềm quản lý phòng trọ - điểm vào ứng dụng Streamlit.

Chạy:  streamlit run app.py
"""

from __future__ import annotations

import os
from pathlib import Path

import streamlit as st

from giao_dien import chu_tro, nguoi_thue
from phongtro.dich_vu import QuanLyPhongTro
from phongtro.du_lieu_mau import TAI_KHOAN_MAU, nap_du_lieu_mau

CSDL_MAC_DINH = str(Path(__file__).parent / "data" / "phongtro.db")

st.set_page_config(page_title="Quản lý phòng trọ", page_icon="🏠", layout="wide")


@st.cache_resource
def lay_he_thong(duong_dan: str) -> QuanLyPhongTro:
    ql = QuanLyPhongTro(duong_dan)
    nap_du_lieu_mau(ql)
    return ql


def man_hinh_dang_nhap(ql: QuanLyPhongTro) -> None:
    st.title("🏠 Quản lý phòng trọ")
    st.caption("Đăng nhập theo vai trò của bạn.")
    tab_chu, tab_thue = st.tabs(["Chủ trọ", "Người thuê"])

    with tab_chu, st.form("dn_chu_tro"):
        ten = st.text_input("Tên đăng nhập")
        mk = st.text_input("Mật khẩu", type="password")
        if st.form_submit_button("Đăng nhập", type="primary"):
            if ql.dang_nhap_chu_tro(ten, mk):
                st.session_state.vai_tro = "chu_tro"
                st.rerun()
            st.error("Sai tên đăng nhập hoặc mật khẩu.")
    with tab_chu:
        st.info(f"Tài khoản dùng thử: **{TAI_KHOAN_MAU[0]}** / **{TAI_KHOAN_MAU[1]}**")

    with tab_thue, st.form("dn_nguoi_thue"):
        sdt = st.text_input("Số điện thoại")
        bon_so = st.text_input("4 số cuối CCCD", max_chars=4, type="password")
        if st.form_submit_button("Đăng nhập", type="primary"):
            nt = ql.dang_nhap_nguoi_thue(sdt, bon_so)
            if nt:
                st.session_state.vai_tro = "nguoi_thue"
                st.session_state.nguoi_thue_id = nt["id"]
                st.rerun()
            st.error("Thông tin không đúng hoặc bạn không còn hợp đồng thuê.")
    with tab_thue:
        st.info("Dùng thử: SĐT **0912000001**, 4 số cuối CCCD **1234**")


def main() -> None:
    ql = lay_he_thong(os.environ.get("PHONGTRO_DB", CSDL_MAC_DINH))
    vai_tro = st.session_state.get("vai_tro")
    if vai_tro is None:
        man_hinh_dang_nhap(ql)
        return
    with st.sidebar:
        if st.button("Đăng xuất", width="stretch"):
            st.session_state.clear()
            st.rerun()
    if vai_tro == "chu_tro":
        chu_tro.hien_thi(ql)
    else:
        nguoi_thue.hien_thi(ql, st.session_state.nguoi_thue_id)


main()
