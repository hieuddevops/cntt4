"""Giao diện của chủ trọ."""

from __future__ import annotations

from datetime import date
from typing import Callable

import pandas as pd
import streamlit as st

from phongtro import nghiep_vu as nv
from phongtro.dich_vu import TRANG_THAI_SU_CO, QuanLyPhongTro
from phongtro.nghiep_vu import LoiNghiepVu, dinh_dang_tien

from . import bang

CHUC_NANG = [
    "Tổng quan", "Phòng", "Người thuê", "Hợp đồng", "Ghi điện nước",
    "Hóa đơn", "Sự cố", "Báo cáo", "Cấu hình",
]


def _thuc_hien(hanh_dong: Callable[[], object], thanh_cong: str) -> None:
    """Gọi lớp điều khiển; lỗi nghiệp vụ hiện ra màn hình thay vì làm sập ứng dụng."""
    try:
        hanh_dong()
    except LoiNghiepVu as e:
        st.error(str(e))
        return
    st.session_state.thong_bao = thanh_cong
    st.rerun()


def _thang_hien_tai() -> str:
    return date.today().strftime("%Y-%m")


def _chon_thang(nhan: str, khoa: str) -> str:
    thang = _thang_hien_tai()
    ds = [thang]
    for _ in range(11):
        thang = nv.thang_truoc(thang)
        ds.append(thang)
    return st.selectbox(nhan, ds, index=1, key=khoa)


def hien_thi(ql: QuanLyPhongTro) -> None:
    with st.sidebar:
        st.subheader("👤 Chủ trọ")
        trang = st.radio("Chức năng", CHUC_NANG, label_visibility="collapsed")
    if thong_bao := st.session_state.pop("thong_bao", None):
        st.success(thong_bao)
    {
        "Tổng quan": trang_tong_quan, "Phòng": trang_phong, "Người thuê": trang_nguoi_thue,
        "Hợp đồng": trang_hop_dong, "Ghi điện nước": trang_ghi_dien_nuoc,
        "Hóa đơn": trang_hoa_don, "Sự cố": trang_su_co, "Báo cáo": trang_bao_cao,
        "Cấu hình": trang_cau_hinh,
    }[trang](ql)


# ---------------------------------------------------------------- các trang

def trang_tong_quan(ql: QuanLyPhongTro) -> None:
    st.header("Tổng quan")
    tq = ql.tong_quan()
    c = st.columns(4)
    c[0].metric("Phòng đang thuê", f"{tq['dang_thue']}/{tq['tong_phong']}")
    c[1].metric("Phòng trống", tq["trong"])
    c[2].metric("Công nợ", dinh_dang_tien(tq["cong_no"]))
    c[3].metric("Hóa đơn quá hạn", tq["hoa_don_qua_han"])

    st.subheader("Sơ đồ phòng")
    mau = {"Đang thuê": "🟢", "Trống": "⚪", "Bảo trì": "🟠"}
    phong = ql.danh_sach_phong()
    cot = st.columns(3)
    for i, p in enumerate(phong):
        with cot[i % 3].container(border=True):
            st.markdown(f"**{mau[p['trang_thai']]} {p['ma_phong']}** · {p['trang_thai']}")
            st.caption(
                f"Tầng {p['tang']} · {p['dien_tich']:g} m² · {dinh_dang_tien(p['gia_thue'])}/tháng"
            )
            if p["nguoi_dai_dien"]:
                st.caption(f"{p['nguoi_dai_dien']} ({p['so_nguoi']}/{p['suc_chua']} người)")

    qua_han = [h for h in ql.danh_sach_hoa_don() if h["trang_thai"] == nv.QUA_HAN]
    if qua_han:
        st.subheader("⚠️ Hóa đơn quá hạn")
        bang(qua_han, {"ma_phong": "Phòng", "ho_ten": "Người thuê", "thang": "Tháng",
                       "tong_tien": "Số tiền", "han_thanh_toan": "Hạn nộp"}, ("tong_tien",))
    if tq["su_co_moi"]:
        st.info(f"Có {tq['su_co_moi']} sự cố chưa xử lý xong, xem ở mục **Sự cố**.")


def trang_phong(ql: QuanLyPhongTro) -> None:
    st.header("Quản lý phòng")
    bang(ql.danh_sach_phong(),
         {"ma_phong": "Mã phòng", "tang": "Tầng", "dien_tich": "Diện tích (m²)",
          "gia_thue": "Giá thuê", "suc_chua": "Sức chứa", "trang_thai": "Trạng thái",
          "nguoi_dai_dien": "Người đại diện", "ghi_chu": "Ghi chú"}, ("gia_thue",))

    tab_them, tab_sua, tab_xoa = st.tabs(["Thêm phòng", "Sửa phòng", "Xóa phòng"])
    with tab_them, st.form("them_phong", clear_on_submit=True):
        c = st.columns(5)
        ma = c[0].text_input("Mã phòng", placeholder="P401")
        tang = c[1].number_input("Tầng", 1, 50, 1)
        dt = c[2].number_input("Diện tích (m²)", 1.0, 500.0, 20.0)
        gia = c[3].number_input("Giá thuê (đ)", 0, 100_000_000, 2_500_000, step=100_000)
        sc = c[4].number_input("Sức chứa", 1, 20, 2)
        ghi_chu = st.text_input("Ghi chú")
        if st.form_submit_button("Thêm phòng", type="primary"):
            _thuc_hien(lambda: ql.them_phong(ma, tang, dt, gia, sc, ghi_chu), f"Đã thêm phòng {ma.upper()}.")

    phong = ql.danh_sach_phong()
    with tab_sua:
        if phong:
            ma = st.selectbox("Chọn phòng", [p["ma_phong"] for p in phong], key="sua_ma")
            p = next(x for x in phong if x["ma_phong"] == ma)
            with st.form("sua_phong"):
                c = st.columns(3)
                gia = c[0].number_input("Giá thuê (đ)", 0, 100_000_000, p["gia_thue"], step=100_000)
                sc = c[1].number_input("Sức chứa", 1, 20, p["suc_chua"])
                bt = c[2].checkbox("Đang bảo trì", bool(p["bao_tri"]))
                ghi_chu = st.text_input("Ghi chú", p["ghi_chu"] or "")
                st.caption("Giá mới áp dụng cho hợp đồng lập sau; hợp đồng đang chạy giữ giá cũ.")
                if st.form_submit_button("Lưu thay đổi", type="primary"):
                    _thuc_hien(lambda: ql.sua_phong(ma, gia, sc, bt, ghi_chu), f"Đã cập nhật phòng {ma}.")
    with tab_xoa:
        if phong:
            ma = st.selectbox("Chọn phòng", [p["ma_phong"] for p in phong], key="xoa_ma")
            st.warning("Chỉ xóa được phòng chưa từng có hợp đồng.")
            if st.button("Xóa phòng", type="primary"):
                _thuc_hien(lambda: ql.xoa_phong(ma), f"Đã xóa phòng {ma}.")


def trang_nguoi_thue(ql: QuanLyPhongTro) -> None:
    st.header("Người thuê")
    bang(ql.danh_sach_nguoi_thue(),
         {"ho_ten": "Họ tên", "cccd": "CCCD", "sdt": "Điện thoại",
          "que_quan": "Quê quán", "ma_phong": "Đang ở phòng"})
    st.subheader("Thêm người thuê")
    with st.form("them_nguoi_thue", clear_on_submit=True):
        c = st.columns(4)
        ten = c[0].text_input("Họ tên")
        cccd = c[1].text_input("Số CCCD (12 số)", max_chars=12)
        sdt = c[2].text_input("Số điện thoại", max_chars=10)
        que = c[3].text_input("Quê quán")
        if st.form_submit_button("Thêm", type="primary"):
            _thuc_hien(lambda: ql.them_nguoi_thue(ten, cccd, sdt, que), f"Đã thêm người thuê {ten}.")


def trang_hop_dong(ql: QuanLyPhongTro) -> None:
    st.header("Hợp đồng thuê")
    ds = ql.danh_sach_hop_dong()
    for h in ds:
        h["tinh_trang"] = "Hiệu lực" if h["hieu_luc"] else "Đã kết thúc"
    bang(ds, {"id": "Số HĐ", "ma_phong": "Phòng", "ho_ten": "Người đại diện",
              "ngay_bat_dau": "Bắt đầu", "ngay_ket_thuc": "Kết thúc", "gia_thue": "Giá thuê",
              "tien_coc": "Tiền cọc", "so_nguoi": "Số người", "tinh_trang": "Tình trạng"},
         ("gia_thue", "tien_coc"))

    tab_lap, tab_kt = st.tabs(["Lập hợp đồng", "Kết thúc hợp đồng (trả phòng)"])
    with tab_lap:
        trong = [p for p in ql.danh_sach_phong() if p["trang_thai"] == "Trống"]
        chua_thue = [n for n in ql.danh_sach_nguoi_thue() if not n["ma_phong"]]
        if not trong:
            st.info("Không còn phòng trống.")
        elif not chua_thue:
            st.info("Không có người thuê nào đang chờ. Hãy thêm người thuê trước.")
        else:
            with st.form("lap_hop_dong"):
                c = st.columns(3)
                ma = c[0].selectbox("Phòng trống", [p["ma_phong"] for p in trong])
                nt = c[1].selectbox("Người đại diện", chua_thue,
                                    format_func=lambda n: f"{n['ho_ten']} ({n['sdt']})")
                bd = c[2].date_input("Ngày bắt đầu", date.today(), format="DD/MM/YYYY")
                c = st.columns(4)
                so_nguoi = c[0].number_input("Số người ở", 1, 20, 1)
                coc = c[1].number_input("Tiền cọc (đ)", 0, 100_000_000, 0, step=100_000)
                dien = c[2].number_input("Chỉ số điện đầu", 0, 10_000_000, 0)
                nuoc = c[3].number_input("Chỉ số nước đầu", 0, 10_000_000, 0)
                if st.form_submit_button("Lập hợp đồng", type="primary"):
                    _thuc_hien(lambda: ql.lap_hop_dong(ma, nt["id"], bd, so_nguoi, coc, dien, nuoc),
                               f"Đã lập hợp đồng phòng {ma}.")
    with tab_kt:
        hieu_luc = [h for h in ds if h["hieu_luc"]]
        if not hieu_luc:
            st.info("Không có hợp đồng hiệu lực.")
        else:
            with st.form("ket_thuc_hd"):
                h = st.selectbox("Hợp đồng", hieu_luc,
                                 format_func=lambda h: f"HĐ {h['id']} - {h['ma_phong']} - {h['ho_ten']}")
                kt = st.date_input("Ngày trả phòng", date.today(), format="DD/MM/YYYY")
                st.caption("Nhớ ghi chỉ số và lập hóa đơn tháng cuối trước khi kết thúc hợp đồng.")
                if st.form_submit_button("Kết thúc hợp đồng", type="primary"):
                    _thuc_hien(lambda: ql.ket_thuc_hop_dong(h["id"], kt),
                               f"Đã kết thúc hợp đồng phòng {h['ma_phong']}.")


def trang_ghi_dien_nuoc(ql: QuanLyPhongTro) -> None:
    st.header("Ghi chỉ số điện nước")
    thang = _chon_thang("Tháng", "thang_chi_so")
    hop_dong = ql.danh_sach_hop_dong(chi_hieu_luc=True)
    if not hop_dong:
        st.info("Không có phòng nào đang thuê.")
        return
    da_ghi = {c["ma_phong"]: c for c in ql.danh_sach_chi_so(thang)}
    with st.form("ghi_chi_so"):
        nhap = {}
        for hd in hop_dong:
            ma = hd["ma_phong"]
            if thang < hd["ngay_bat_dau"][:7]:
                continue
            dien_cu, nuoc_cu = ql.chi_so_cu(ma, thang)
            cu = da_ghi.get(ma)
            c = st.columns([1, 2, 2])
            c[0].markdown(f"**{ma}**  \n{'✅ đã ghi' if cu else '✏️ chưa ghi'}")
            d = c[1].number_input(f"Điện mới (cũ: {dien_cu})", 0, 10_000_000,
                                  cu["dien_moi"] if cu else dien_cu, key=f"d_{ma}")
            n = c[2].number_input(f"Nước mới (cũ: {nuoc_cu})", 0, 10_000_000,
                                  cu["nuoc_moi"] if cu else nuoc_cu, key=f"n_{ma}")
            nhap[ma] = (d, n)
        if st.form_submit_button("Lưu chỉ số", type="primary"):
            loi = []
            for ma, (d, n) in nhap.items():
                try:
                    ql.ghi_chi_so(ma, thang, d, n)
                except LoiNghiepVu as e:
                    loi.append(f"{ma}: {e}")
            if loi:
                st.error("\n\n".join(loi))
            else:
                st.session_state.thong_bao = f"Đã lưu chỉ số tháng {thang}."
                st.rerun()


def trang_hoa_don(ql: QuanLyPhongTro) -> None:
    st.header("Hóa đơn")
    thang = _chon_thang("Tháng", "thang_hoa_don")
    if st.button(f"Lập hóa đơn tháng {thang} cho tất cả phòng đang thuê", type="primary"):
        ok, loi = ql.lap_hoa_don_ca_thang(thang)
        if ok:
            st.success(f"Đã lập hóa đơn cho: {', '.join(ok)}")
        for e in loi:
            st.warning(e)

    ds = ql.danh_sach_hoa_don(thang=thang)
    bang(ds, {"id": "Số HĐ", "ma_phong": "Phòng", "ho_ten": "Người thuê",
              "tien_phong": "Tiền phòng", "so_dien": "Số điện", "tien_dien": "Tiền điện",
              "so_nuoc": "Số nước", "tien_nuoc": "Tiền nước", "phi_dich_vu": "Dịch vụ",
              "tong_tien": "Tổng", "trang_thai": "Trạng thái"},
         ("tien_phong", "tien_dien", "tien_nuoc", "phi_dich_vu", "tong_tien"))

    chua_tra = [h for h in ds if not h["da_thanh_toan"]]
    if chua_tra:
        st.subheader("Xác nhận thanh toán")
        with st.form("thanh_toan"):
            h = st.selectbox("Hóa đơn", chua_tra, format_func=lambda h:
                             f"{h['ma_phong']} - {h['ho_ten']} - {dinh_dang_tien(h['tong_tien'])}")
            ngay = st.date_input("Ngày nhận tiền", date.today(), format="DD/MM/YYYY")
            if st.form_submit_button("Xác nhận đã thu", type="primary"):
                _thuc_hien(lambda: ql.xac_nhan_thanh_toan(h["id"], ngay),
                           f"Đã ghi nhận thanh toán phòng {h['ma_phong']}.")


def trang_su_co(ql: QuanLyPhongTro) -> None:
    st.header("Sự cố, yêu cầu sửa chữa")
    ds = ql.danh_sach_su_co()
    bang(ds, {"id": "Mã", "ma_phong": "Phòng", "ho_ten": "Người báo", "mo_ta": "Mô tả",
              "ngay_bao": "Ngày báo", "trang_thai": "Trạng thái"})
    chua_xong = [s for s in ds if s["trang_thai"] != "Đã xong"]
    if chua_xong:
        with st.form("cap_nhat_su_co"):
            c = st.columns([3, 2])
            s = c[0].selectbox("Sự cố", chua_xong,
                               format_func=lambda s: f"#{s['id']} {s['ma_phong']}: {s['mo_ta']}")
            tt = c[1].selectbox("Trạng thái mới", TRANG_THAI_SU_CO[1:])
            if st.form_submit_button("Cập nhật", type="primary"):
                _thuc_hien(lambda: ql.cap_nhat_su_co(s["id"], tt), "Đã cập nhật sự cố.")


def trang_bao_cao(ql: QuanLyPhongTro) -> None:
    st.header("Báo cáo doanh thu")
    ds = ql.bao_cao_doanh_thu()
    if not ds:
        st.caption("Chưa có hóa đơn.")
        return
    df = pd.DataFrame(ds).set_index("thang")
    st.bar_chart(df[["da_thu", "con_no"]].rename(columns={"da_thu": "Đã thu", "con_no": "Còn nợ"}),
                 stack=True, y_label="đồng", x_label="Tháng")
    bang(ds, {"thang": "Tháng", "phai_thu": "Phải thu", "da_thu": "Đã thu", "con_no": "Còn nợ",
              "tien_dien": "Tiền điện", "tien_nuoc": "Tiền nước"},
         ("phai_thu", "da_thu", "con_no", "tien_dien", "tien_nuoc"))


def trang_cau_hinh(ql: QuanLyPhongTro) -> None:
    st.header("Cấu hình đơn giá")
    ch = ql.lay_cau_hinh()
    with st.form("cau_hinh"):
        c = st.columns(3)
        dien = c[0].number_input("Giá điện (đ/kWh)", 0, 100_000, ch["don_gia_dien"], step=100)
        nuoc = c[1].number_input("Giá nước (đ/m³)", 0, 1_000_000, ch["don_gia_nuoc"], step=1000)
        dv = c[2].number_input("Phí dịch vụ (đ/phòng/tháng)", 0, 10_000_000, ch["phi_dich_vu"], step=10_000)
        st.caption("Đơn giá mới chỉ áp dụng cho hóa đơn lập sau khi lưu.")
        if st.form_submit_button("Lưu", type="primary"):
            _thuc_hien(lambda: ql.cap_nhat_cau_hinh(dien, nuoc, dv), "Đã lưu cấu hình.")
