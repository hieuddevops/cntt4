"""Giao diện của người thuê."""

from __future__ import annotations

import streamlit as st

from phongtro.dich_vu import QuanLyPhongTro
from phongtro.nghiep_vu import LoiNghiepVu, dinh_dang_tien

from . import bang


def hien_thi(ql: QuanLyPhongTro, nguoi_thue_id: int) -> None:
    hd = ql.hop_dong_hieu_luc_cua_nguoi_thue(nguoi_thue_id)
    if hd is None:
        st.warning("Hợp đồng của bạn đã kết thúc.")
        return
    phong = ql.lay_phong(hd["ma_phong"])
    with st.sidebar:
        st.subheader(f"🔑 Phòng {hd['ma_phong']}")
        trang = st.radio("Chức năng", ["Phòng của tôi", "Hóa đơn", "Báo sự cố"],
                         label_visibility="collapsed")
    if thong_bao := st.session_state.pop("thong_bao", None):
        st.success(thong_bao)

    if trang == "Phòng của tôi":
        st.header(f"Phòng {hd['ma_phong']}")
        c = st.columns(4)
        c[0].metric("Giá thuê", dinh_dang_tien(hd["gia_thue"]))
        c[1].metric("Tiền cọc", dinh_dang_tien(hd["tien_coc"]))
        c[2].metric("Số người", f"{hd['so_nguoi']}/{phong['suc_chua']}")
        c[3].metric("Ở từ ngày", hd["ngay_bat_dau"])
        cau_hinh = ql.lay_cau_hinh()
        st.caption(
            f"Giá điện {dinh_dang_tien(cau_hinh['don_gia_dien'])}/kWh · "
            f"giá nước {dinh_dang_tien(cau_hinh['don_gia_nuoc'])}/m³ · "
            f"phí dịch vụ {dinh_dang_tien(cau_hinh['phi_dich_vu'])}/tháng"
        )

    elif trang == "Hóa đơn":
        st.header("Hóa đơn của tôi")
        ds = ql.danh_sach_hoa_don(hop_dong_id=hd["id"])
        no = sum(h["tong_tien"] for h in ds if not h["da_thanh_toan"])
        st.metric("Tổng tiền chưa thanh toán", dinh_dang_tien(no))
        bang(ds, {"thang": "Tháng", "tien_phong": "Tiền phòng", "so_dien": "Số điện",
                  "tien_dien": "Tiền điện", "so_nuoc": "Số nước", "tien_nuoc": "Tiền nước",
                  "phi_dich_vu": "Dịch vụ", "tong_tien": "Tổng", "han_thanh_toan": "Hạn nộp",
                  "trang_thai": "Trạng thái"},
             ("tien_phong", "tien_dien", "tien_nuoc", "phi_dich_vu", "tong_tien"))

    else:
        st.header("Báo sự cố")
        with st.form("bao_su_co", clear_on_submit=True):
            mo_ta = st.text_area("Mô tả sự cố", placeholder="Ví dụ: bóng đèn nhà vệ sinh bị cháy")
            if st.form_submit_button("Gửi", type="primary"):
                try:
                    ql.bao_su_co(hd["ma_phong"], nguoi_thue_id, mo_ta)
                    st.session_state.thong_bao = "Đã gửi, chủ trọ sẽ liên hệ sớm."
                    st.rerun()
                except LoiNghiepVu as e:
                    st.error(str(e))
        bang(ql.danh_sach_su_co(hd["ma_phong"]),
             {"ngay_bao": "Ngày báo", "mo_ta": "Mô tả", "trang_thai": "Trạng thái"})
