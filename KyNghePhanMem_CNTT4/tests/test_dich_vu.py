"""Kiểm thử tích hợp: lớp điều khiển + CSDL SQLite trong bộ nhớ (báo cáo, mục 5.4)."""

from datetime import date

import pytest

from phongtro.dich_vu import QuanLyPhongTro
from phongtro.du_lieu_mau import nap_du_lieu_mau
from phongtro.nghiep_vu import LoiNghiepVu


@pytest.fixture
def ql():
    q = QuanLyPhongTro(":memory:")
    q.them_phong("P101", 1, 20, 2_500_000, 2)
    q.them_phong("P102", 1, 25, 3_000_000, 3)
    q.tao_tai_khoan("chutro", "matkhau123")
    return q


@pytest.fixture
def co_hop_dong(ql):
    nt = ql.them_nguoi_thue("Nguyễn Văn An", "001203001234", "0912000001")
    hd = ql.lap_hop_dong("P101", nt, date(2026, 10, 1), 2, 2_500_000, 1200, 340)
    return ql, nt, hd


def test_IT01_dang_nhap_chu_tro(ql):
    assert ql.dang_nhap_chu_tro("chutro", "matkhau123")
    assert not ql.dang_nhap_chu_tro("chutro", "sai")
    assert not ql.dang_nhap_chu_tro("khongco", "matkhau123")


def test_IT02_dang_nhap_nguoi_thue(co_hop_dong):
    ql, nt, hd = co_hop_dong
    assert ql.dang_nhap_nguoi_thue("0912000001", "1234")["hop_dong"]["id"] == hd
    assert ql.dang_nhap_nguoi_thue("0912000001", "9999") is None
    assert ql.dang_nhap_nguoi_thue("0912000001", "") is None
    ql.ket_thuc_hop_dong(hd, date(2026, 11, 30))
    assert ql.dang_nhap_nguoi_thue("0912000001", "1234") is None  # hết hợp đồng


def test_IT03_khong_them_trung_phong_hoac_trung_cccd(ql):
    with pytest.raises(LoiNghiepVu, match="đã tồn tại"):
        ql.them_phong("p101", 1, 20, 2_000_000, 2)  # mã được chuẩn hóa thành P101
    ql.them_nguoi_thue("A B", "001203001234", "0912000001")
    with pytest.raises(LoiNghiepVu, match="CCCD"):
        ql.them_nguoi_thue("C D", "001203001234", "0912000002")


def test_IT04_khong_lap_hai_hop_dong_cho_mot_phong(co_hop_dong):
    ql, _, _ = co_hop_dong
    nt2 = ql.them_nguoi_thue("Trần Thị Bình", "001303005678", "0912000002")
    with pytest.raises(LoiNghiepVu, match="đang có hợp đồng"):
        ql.lap_hop_dong("P101", nt2, date(2026, 11, 1), 1, 0, 0, 0)
    assert {p["ma_phong"]: p["trang_thai"] for p in ql.danh_sach_phong()} == {
        "P101": "Đang thuê", "P102": "Trống"}


def test_IT05_khong_lap_hop_dong_vuot_suc_chua_hoac_phong_bao_tri(ql):
    nt = ql.them_nguoi_thue("A B", "001203001234", "0912000001")
    with pytest.raises(LoiNghiepVu, match="tối đa 2"):
        ql.lap_hop_dong("P101", nt, date(2026, 11, 1), 3, 0, 0, 0)
    ql.sua_phong("P102", 3_000_000, 3, bao_tri=True)
    with pytest.raises(LoiNghiepVu, match="bảo trì"):
        ql.lap_hop_dong("P102", nt, date(2026, 11, 1), 1, 0, 0, 0)


def test_IT06_chi_so_cu_noi_tiep_giua_cac_thang(co_hop_dong):
    ql, _, _ = co_hop_dong
    assert ql.chi_so_cu("P101", "2026-10") == (1200, 340)  # lấy từ hợp đồng
    ql.ghi_chi_so("P101", "2026-10", 1295, 348)
    assert ql.chi_so_cu("P101", "2026-11") == (1295, 348)  # lấy từ tháng trước
    with pytest.raises(LoiNghiepVu, match="nhỏ hơn"):
        ql.ghi_chi_so("P101", "2026-11", 1290, 350)


def test_IT07_quy_trinh_lap_hoa_don_va_thanh_toan(co_hop_dong):
    ql, _, hd = co_hop_dong
    with pytest.raises(LoiNghiepVu, match="chưa ghi chỉ số"):
        ql.lap_hoa_don(hd, "2026-10")
    ql.ghi_chi_so("P101", "2026-10", 1295, 348)
    id_hd = ql.lap_hoa_don(hd, "2026-10")
    h = ql.danh_sach_hoa_don(thang="2026-10", hom_nay=date(2026, 11, 5))[0]
    assert h["tong_tien"] == 2_500_000 + 95 * 3_500 + 8 * 25_000 + 100_000
    assert h["trang_thai"] == "Chưa thanh toán"
    with pytest.raises(LoiNghiepVu, match="đã có hóa đơn"):
        ql.lap_hoa_don(hd, "2026-10")
    with pytest.raises(LoiNghiepVu, match="đã lập hóa đơn"):
        ql.ghi_chi_so("P101", "2026-10", 1300, 350)  # khóa chỉ số sau khi lập hóa đơn
    ql.xac_nhan_thanh_toan(id_hd, date(2026, 11, 3))
    with pytest.raises(LoiNghiepVu, match="đã được thanh toán"):
        ql.xac_nhan_thanh_toan(id_hd)


def test_IT08_doi_don_gia_chi_ap_dung_hoa_don_moi(co_hop_dong):
    ql, _, hd = co_hop_dong
    ql.ghi_chi_so("P101", "2026-10", 1300, 350)
    ql.lap_hoa_don(hd, "2026-10")
    ql.cap_nhat_cau_hinh(4_000, 30_000, 150_000)
    ql.ghi_chi_so("P101", "2026-11", 1400, 360)
    ql.lap_hoa_don(hd, "2026-11")
    ds = {h["thang"]: h for h in ql.danh_sach_hoa_don()}
    assert ds["2026-10"]["tien_dien"] == 100 * 3_500
    assert ds["2026-11"]["tien_dien"] == 100 * 4_000


def test_IT09_khong_xoa_phong_da_co_hop_dong(co_hop_dong):
    ql, _, _ = co_hop_dong
    with pytest.raises(LoiNghiepVu):
        ql.xoa_phong("P101")
    ql.xoa_phong("P102")
    assert [p["ma_phong"] for p in ql.danh_sach_phong()] == ["P101"]


def test_IT10_bao_va_xu_ly_su_co(co_hop_dong):
    ql, nt, _ = co_hop_dong
    with pytest.raises(LoiNghiepVu):
        ql.bao_su_co("P101", nt, "hư")
    sc = ql.bao_su_co("P101", nt, "Vòi nước bị rò")
    ql.cap_nhat_su_co(sc, "Đã xong")
    assert ql.danh_sach_su_co("P101")[0]["trang_thai"] == "Đã xong"
    with pytest.raises(LoiNghiepVu):
        ql.cap_nhat_su_co(sc, "Không rõ")


def test_IT11_du_lieu_mau_va_tong_quan():
    ql = QuanLyPhongTro(":memory:")
    assert nap_du_lieu_mau(ql, date(2026, 12, 1))
    assert not nap_du_lieu_mau(ql, date(2026, 12, 1))  # không nạp lại lần hai
    tq = ql.tong_quan(date(2026, 12, 1))
    assert (tq["dang_thue"], tq["trong"], tq["bao_tri"]) == (4, 1, 1)
    assert tq["hoa_don_qua_han"] == 1
