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


CSS_DANG_NHAP = """
<style>
.block-container { padding-top: 6vh; }
.dn-tieu-de { text-align: center; margin-bottom: 1.5rem; }
.dn-tieu-de .bieu-tuong { font-size: 3.2rem; line-height: 1; }
.dn-tieu-de h1 { padding: 0.4rem 0 0.2rem; margin: 0; font-size: 2rem; }
.dn-tieu-de p { opacity: 0.65; margin: 0; }
div[data-testid="stTabs"] button[role="tab"] { flex: 1; }
div[data-testid="stTabs"] button[role="tab"] p { font-size: 1rem; font-weight: 600; }
div[data-testid="stForm"] { border-radius: 12px; padding: 1.5rem 1.5rem 1rem; }
.dn-goi-y { text-align: center; font-size: 0.85rem; opacity: 0.7; margin-top: 0.75rem; }
.dn-goi-y code { font-size: 0.85rem; }
</style>
"""


def man_hinh_dang_nhap(ql: QuanLyPhongTro) -> None:
    st.markdown(CSS_DANG_NHAP, unsafe_allow_html=True)
    _, giua, _ = st.columns([1, 1.3, 1])
    with giua:
        st.markdown(
            '<div class="dn-tieu-de"><div class="bieu-tuong">🏠</div>'
            "<h1>Quản lý phòng trọ</h1>"
            "<p>Đăng nhập theo vai trò của bạn</p></div>",
            unsafe_allow_html=True,
        )
        tab_chu, tab_thue = st.tabs(["🔑 Chủ trọ", "👤 Người thuê"])

        with tab_chu:
            with st.form("dn_chu_tro"):
                ten = st.text_input("Tên đăng nhập", placeholder="Nhập tên đăng nhập")
                mk = st.text_input("Mật khẩu", type="password", placeholder="Nhập mật khẩu")
                if st.form_submit_button("Đăng nhập", type="primary", width="stretch"):
                    if ql.dang_nhap_chu_tro(ten, mk):
                        st.session_state.vai_tro = "chu_tro"
                        st.rerun()
                    st.error("Sai tên đăng nhập hoặc mật khẩu.")
            st.markdown(
                f'<div class="dn-goi-y">Tài khoản dùng thử: '
                f"<code>{TAI_KHOAN_MAU[0]}</code> / <code>{TAI_KHOAN_MAU[1]}</code></div>",
                unsafe_allow_html=True,
            )

        with tab_thue:
            with st.form("dn_nguoi_thue"):
                sdt = st.text_input("Số điện thoại", placeholder="VD: 0912000001")
                bon_so = st.text_input(
                    "4 số cuối CCCD", max_chars=4, type="password", placeholder="••••"
                )
                if st.form_submit_button("Đăng nhập", type="primary", width="stretch"):
                    nt = ql.dang_nhap_nguoi_thue(sdt, bon_so)
                    if nt:
                        st.session_state.vai_tro = "nguoi_thue"
                        st.session_state.nguoi_thue_id = nt["id"]
                        st.rerun()
                    st.error("Thông tin không đúng hoặc bạn không còn hợp đồng thuê.")
            st.markdown(
                '<div class="dn-goi-y">Dùng thử: SĐT <code>0912000001</code>, '
                "4 số cuối CCCD <code>1234</code></div>",
                unsafe_allow_html=True,
            )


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
