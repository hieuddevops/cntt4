"""Kiểm thử đơn vị các quy tắc nghiệp vụ (báo cáo, mục 5.2 và 5.3).

Mã ca kiểm thử (TCxx) trùng với bảng trong báo cáo.
"""

from datetime import date

import pytest

from phongtro import nghiep_vu as nv
from phongtro.nghiep_vu import LoiNghiepVu

# ================================================================ HỘP ĐEN
# ---- Tính tiền điện: phân lớp tương đương + giá trị biên trên (mới, cũ)


@pytest.mark.parametrize(
    "ma, cu, moi, mong_doi",
    [
        ("TC01", 1200, 1295, 95 * 3_500),   # lớp hợp lệ: mới > cũ
        ("TC02", 1200, 1200, 0),            # biên: mới = cũ, không dùng điện
        ("TC03", 1200, 1201, 3_500),        # biên: mới = cũ + 1
        ("TC04", 0, 0, 0),                  # biên: công tơ mới lắp
    ],
)
def test_tien_dien_hop_le(ma, cu, moi, mong_doi):
    assert nv.tinh_tien_tieu_thu(cu, moi, 3_500, "Chỉ số điện") == mong_doi


@pytest.mark.parametrize(
    "ma, cu, moi, thong_bao",
    [
        ("TC05", 1200, 1199, "nhỏ hơn chỉ số cũ"),  # biên: mới = cũ − 1
        ("TC06", -1, 10, "không được âm"),           # lớp không hợp lệ: số âm
        ("TC07", 10, -5, "không được âm"),
    ],
)
def test_tien_dien_khong_hop_le(ma, cu, moi, thong_bao):
    with pytest.raises(LoiNghiepVu, match=thong_bao):
        nv.tinh_tien_tieu_thu(cu, moi, 3_500, "Chỉ số điện")


# ---- Số người ở so với sức chứa (phòng 3 người)


@pytest.mark.parametrize("ma, so_nguoi", [("TC08", 1), ("TC09", 3)])
def test_so_nguoi_hop_le(ma, so_nguoi):
    nv.kiem_tra_so_nguoi(so_nguoi, 3)


@pytest.mark.parametrize("ma, so_nguoi", [("TC10", 0), ("TC11", 4)])
def test_so_nguoi_khong_hop_le(ma, so_nguoi):
    with pytest.raises(LoiNghiepVu):
        nv.kiem_tra_so_nguoi(so_nguoi, 3)


# ---- Thông tin người thuê


@pytest.mark.parametrize(
    "ma, cccd, hop_le",
    [
        ("TC12", "001203001234", True),
        ("TC13", "00120300123", False),    # 11 số
        ("TC14", "0012030012345", False),  # 13 số
        ("TC15", "00120300123a", False),   # có chữ
    ],
)
def test_cccd(ma, cccd, hop_le):
    if hop_le:
        assert nv.kiem_tra_cccd(cccd) == cccd
    else:
        with pytest.raises(LoiNghiepVu):
            nv.kiem_tra_cccd(cccd)


@pytest.mark.parametrize(
    "ma, sdt, hop_le",
    [
        ("TC16", "0912345678", True),
        ("TC17", "0912 345 678", True),   # có khoảng trắng: được chuẩn hóa
        ("TC18", "912345678", False),     # thiếu số 0 đầu
        ("TC19", "09123456789", False),   # 11 số
    ],
)
def test_sdt(ma, sdt, hop_le):
    if hop_le:
        assert nv.kiem_tra_sdt(sdt) == "0912345678"
    else:
        with pytest.raises(LoiNghiepVu):
            nv.kiem_tra_sdt(sdt)


@pytest.mark.parametrize("thang", ["2026-13", "2026-00", "26-11", "2026/11", ""])
def test_thang_khong_hop_le(thang):
    """TC20: tháng sai định dạng."""
    with pytest.raises(LoiNghiepVu):
        nv.kiem_tra_thang(thang)


# ---- Trạng thái hóa đơn (hạn nộp: ngày 10 tháng sau)


@pytest.mark.parametrize(
    "ma, da_tra, thang, hom_nay, mong_doi",
    [
        ("TC21", True, "2026-10", date(2026, 12, 1), nv.DA_THANH_TOAN),
        ("TC22", False, "2026-11", date(2026, 12, 10), nv.CHUA_THANH_TOAN),  # đúng hạn chót
        ("TC23", False, "2026-11", date(2026, 12, 11), nv.QUA_HAN),          # quá 1 ngày
        ("TC24", False, "2026-12", date(2027, 1, 11), nv.QUA_HAN),           # hóa đơn tháng 12
    ],
)
def test_trang_thai_hoa_don(ma, da_tra, thang, hom_nay, mong_doi):
    assert nv.trang_thai_hoa_don(da_tra, thang, hom_nay) == mong_doi


# ================================================================ HỘP TRẮNG
# Hàm tinh_tien_phong có 5 nút quyết định nhị phân:
#   D1  gia_thue < 0                  -> báo lỗi
#   D2  ngay_ket_thuc is None         -> ở đến cuối tháng
#   D3  ngay_ket_thuc < ngay_bat_dau  -> báo lỗi
#   D4  den_ngay < tu_ngay            -> 0 đồng
#   D5  so_ngay_o == so_ngay_thang    -> đủ giá thuê, ngược lại tính theo ngày
# Độ phức tạp Cyclomatic C = P + 1 = 5 + 1 = 6 -> 6 đường cơ bản (TC25..TC30).

GIA = 3_000_000


def test_TC25_duong_1_gia_thue_am():
    with pytest.raises(LoiNghiepVu, match="Giá thuê"):
        nv.tinh_tien_phong(-1, "2026-11", date(2026, 11, 1))


def test_TC26_duong_2_chua_vao_o_trong_thang():
    # Hợp đồng bắt đầu 01/12 -> tháng 11 không tính tiền
    assert nv.tinh_tien_phong(GIA, "2026-11", date(2026, 12, 1)) == 0


def test_TC27_duong_3_o_tron_thang():
    assert nv.tinh_tien_phong(GIA, "2026-11", date(2026, 1, 1)) == GIA


def test_TC28_duong_4_vao_o_giua_thang():
    # 15/11 -> 30/11 = 16 ngày; 3.000.000 × 16/30 = 1.600.000
    assert nv.tinh_tien_phong(GIA, "2026-11", date(2026, 11, 15)) == 1_600_000


def test_TC29_duong_5_ket_thuc_truoc_bat_dau():
    with pytest.raises(LoiNghiepVu, match="Ngày kết thúc"):
        nv.tinh_tien_phong(GIA, "2026-11", date(2026, 11, 10), date(2026, 11, 5))


def test_TC30_duong_6_tra_phong_giua_thang():
    # 01/11 -> 10/11 = 10 ngày; 3.000.000 × 10/30 = 1.000.000
    assert nv.tinh_tien_phong(GIA, "2026-11", date(2026, 1, 1), date(2026, 11, 10)) == 1_000_000


def test_TC31_da_tra_phong_tu_thang_truoc():
    # Bổ sung: D2 sai, D3 sai, D4 đúng
    assert nv.tinh_tien_phong(GIA, "2026-11", date(2026, 9, 1), date(2026, 10, 20)) == 0


def test_TC32_tra_phong_dung_ngay_cuoi_thang():
    # Bổ sung: D2 sai, D3 sai, D4 sai, D5 đúng
    assert nv.tinh_tien_phong(GIA, "2026-11", date(2026, 9, 1), date(2026, 11, 30)) == GIA


def test_TC33_lam_tron_nghin_va_thang_2_nam_nhuan():
    # Tháng 2/2028 có 29 ngày; vào ở 20/2 -> 10 ngày; 2.500.000 × 10/29 = 862.068,96 -> 862.000
    assert nv.tinh_tien_phong(2_500_000, "2028-02", date(2028, 2, 20)) == 862_000


def test_TC34_tinh_hoa_don_tong_hop():
    ct = nv.tinh_hoa_don(
        gia_thue=2_500_000, thang="2026-11", ngay_bat_dau=date(2026, 9, 1), ngay_ket_thuc=None,
        dien_cu=1295, dien_moi=1402, nuoc_cu=348, nuoc_moi=357,
    )
    assert (ct.so_dien, ct.tien_dien) == (107, 374_500)
    assert (ct.so_nuoc, ct.tien_nuoc) == (9, 225_000)
    assert ct.tong == 2_500_000 + 374_500 + 225_000 + 100_000


def test_TC35_khong_o_thi_khong_thu_phi_dich_vu():
    ct = nv.tinh_hoa_don(
        gia_thue=2_500_000, thang="2026-11", ngay_bat_dau=date(2026, 12, 1), ngay_ket_thuc=None,
        dien_cu=0, dien_moi=0, nuoc_cu=0, nuoc_moi=0,
    )
    assert ct.tong == 0


def test_lam_tron_nghin():
    assert nv.lam_tron_nghin(1_499) == 1_000
    assert nv.lam_tron_nghin(1_500) == 2_000


def test_thang_truoc_va_dinh_dang():
    assert nv.thang_truoc("2026-01") == "2025-12"
    assert nv.thang_truoc("2026-11") == "2026-10"
    assert nv.dinh_dang_tien(3_199_500) == "3.199.500 đ"
