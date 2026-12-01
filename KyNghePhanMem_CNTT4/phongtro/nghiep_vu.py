"""Quy tắc nghiệp vụ của hệ thống quản lý phòng trọ.

Các hàm ở đây không truy cập CSDL, chỉ nhận dữ liệu và trả kết quả,
nên được kiểm thử trực tiếp bằng kỹ thuật hộp đen và hộp trắng (báo cáo, Chương 5).
"""

from __future__ import annotations

import calendar
import re
from dataclasses import dataclass
from datetime import date
from decimal import ROUND_HALF_UP, Decimal

# Giá trị mặc định; chủ trọ có thể sửa trong trang Cấu hình.
DON_GIA_DIEN_MAC_DINH = 3_500  # đồng / kWh
DON_GIA_NUOC_MAC_DINH = 25_000  # đồng / m3
PHI_DICH_VU_MAC_DINH = 100_000  # đồng / phòng / tháng (rác, wifi)
NGAY_HAN_THANH_TOAN = 10  # hạn nộp: ngày 10 của tháng kế tiếp

CHUA_THANH_TOAN = "Chưa thanh toán"
DA_THANH_TOAN = "Đã thanh toán"
QUA_HAN = "Quá hạn"

_MAU_THANG = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")
_MAU_CCCD = re.compile(r"^\d{12}$")
_MAU_SDT = re.compile(r"^0\d{9}$")


class LoiNghiepVu(ValueError):
    """Dữ liệu vi phạm quy tắc nghiệp vụ; thông báo hiển thị thẳng cho người dùng."""


# ---------------------------------------------------------------- kiểm tra dữ liệu

def kiem_tra_thang(thang: str) -> tuple[int, int]:
    """Kiểm tra chuỗi tháng dạng 'YYYY-MM' và trả về (năm, tháng)."""
    if not isinstance(thang, str) or not _MAU_THANG.match(thang):
        raise LoiNghiepVu(f"Tháng '{thang}' không hợp lệ, cần dạng YYYY-MM.")
    nam, so_thang = thang.split("-")
    return int(nam), int(so_thang)


def kiem_tra_cccd(cccd: str) -> str:
    cccd = (cccd or "").strip()
    if not _MAU_CCCD.match(cccd):
        raise LoiNghiepVu("Số CCCD phải gồm đúng 12 chữ số.")
    return cccd


def kiem_tra_sdt(sdt: str) -> str:
    sdt = (sdt or "").strip().replace(" ", "")
    if not _MAU_SDT.match(sdt):
        raise LoiNghiepVu("Số điện thoại phải gồm 10 chữ số và bắt đầu bằng 0.")
    return sdt


def kiem_tra_so_nguoi(so_nguoi: int, suc_chua: int) -> None:
    if so_nguoi < 1:
        raise LoiNghiepVu("Số người ở phải từ 1 trở lên.")
    if so_nguoi > suc_chua:
        raise LoiNghiepVu(f"Phòng chỉ chứa tối đa {suc_chua} người.")


def kiem_tra_chi_so(chi_so_cu: int, chi_so_moi: int, ten: str = "Chỉ số") -> int:
    """Trả về lượng tiêu thụ = mới − cũ; báo lỗi nếu số âm hoặc mới nhỏ hơn cũ."""
    if chi_so_cu < 0 or chi_so_moi < 0:
        raise LoiNghiepVu(f"{ten} không được âm.")
    if chi_so_moi < chi_so_cu:
        raise LoiNghiepVu(
            f"{ten} mới ({chi_so_moi}) nhỏ hơn chỉ số cũ ({chi_so_cu})."
        )
    return chi_so_moi - chi_so_cu


# ---------------------------------------------------------------- tính tiền

def lam_tron_nghin(so_tien: Decimal | int) -> int:
    """Làm tròn đến hàng nghìn đồng (0,5 nghìn làm tròn lên)."""
    nghin = (Decimal(so_tien) / 1000).quantize(Decimal("1"), rounding=ROUND_HALF_UP)
    return int(nghin) * 1000


def tinh_tien_tieu_thu(chi_so_cu: int, chi_so_moi: int, don_gia: int, ten: str) -> int:
    if don_gia < 0:
        raise LoiNghiepVu("Đơn giá không được âm.")
    return kiem_tra_chi_so(chi_so_cu, chi_so_moi, ten) * don_gia


def tinh_tien_phong(
    gia_thue: int, thang: str, ngay_bat_dau: date, ngay_ket_thuc: date | None = None
) -> int:
    """Tiền phòng của một tháng, tính theo số ngày ở thực tế.

    - Ở trọn tháng: thu đủ giá thuê.
    - Vào ở hoặc trả phòng giữa tháng: giá thuê × số ngày ở / số ngày của tháng,
      làm tròn đến nghìn đồng.
    - Không ở ngày nào trong tháng: 0.
    """
    # Các nút quyết định D1..D5 tương ứng đồ thị dòng điều khiển trong báo cáo (mục 5.3).
    if gia_thue < 0:  # D1
        raise LoiNghiepVu("Giá thuê không được âm.")
    nam, so_thang = kiem_tra_thang(thang)
    so_ngay_thang = calendar.monthrange(nam, so_thang)[1]
    dau_thang = date(nam, so_thang, 1)
    cuoi_thang = date(nam, so_thang, so_ngay_thang)

    if ngay_ket_thuc is None:  # D2
        den_ngay = cuoi_thang
    else:
        if ngay_ket_thuc < ngay_bat_dau:  # D3
            raise LoiNghiepVu("Ngày kết thúc hợp đồng trước ngày bắt đầu.")
        den_ngay = min(cuoi_thang, ngay_ket_thuc)
    tu_ngay = max(dau_thang, ngay_bat_dau)

    if den_ngay < tu_ngay:  # D4
        return 0
    so_ngay_o = (den_ngay - tu_ngay).days + 1
    if so_ngay_o == so_ngay_thang:  # D5
        return gia_thue
    return lam_tron_nghin(Decimal(gia_thue) * so_ngay_o / so_ngay_thang)


@dataclass(frozen=True)
class ChiTietHoaDon:
    tien_phong: int
    so_dien: int
    tien_dien: int
    so_nuoc: int
    tien_nuoc: int
    phi_dich_vu: int

    @property
    def tong(self) -> int:
        return self.tien_phong + self.tien_dien + self.tien_nuoc + self.phi_dich_vu


def tinh_hoa_don(
    *,
    gia_thue: int,
    thang: str,
    ngay_bat_dau: date,
    ngay_ket_thuc: date | None,
    dien_cu: int,
    dien_moi: int,
    nuoc_cu: int,
    nuoc_moi: int,
    don_gia_dien: int = DON_GIA_DIEN_MAC_DINH,
    don_gia_nuoc: int = DON_GIA_NUOC_MAC_DINH,
    phi_dich_vu: int = PHI_DICH_VU_MAC_DINH,
) -> ChiTietHoaDon:
    if phi_dich_vu < 0:
        raise LoiNghiepVu("Phí dịch vụ không được âm.")
    tien_phong = tinh_tien_phong(gia_thue, thang, ngay_bat_dau, ngay_ket_thuc)
    return ChiTietHoaDon(
        tien_phong=tien_phong,
        so_dien=kiem_tra_chi_so(dien_cu, dien_moi, "Chỉ số điện"),
        tien_dien=tinh_tien_tieu_thu(dien_cu, dien_moi, don_gia_dien, "Chỉ số điện"),
        so_nuoc=kiem_tra_chi_so(nuoc_cu, nuoc_moi, "Chỉ số nước"),
        tien_nuoc=tinh_tien_tieu_thu(nuoc_cu, nuoc_moi, don_gia_nuoc, "Chỉ số nước"),
        # Không ở ngày nào trong tháng thì không thu phí dịch vụ.
        phi_dich_vu=phi_dich_vu if tien_phong > 0 else 0,
    )


def han_thanh_toan(thang: str) -> date:
    """Hạn nộp tiền của hóa đơn tháng `thang`: ngày 10 của tháng kế tiếp."""
    nam, so_thang = kiem_tra_thang(thang)
    if so_thang == 12:
        return date(nam + 1, 1, NGAY_HAN_THANH_TOAN)
    return date(nam, so_thang + 1, NGAY_HAN_THANH_TOAN)


def trang_thai_hoa_don(da_thanh_toan: bool, thang: str, hom_nay: date) -> str:
    if da_thanh_toan:
        return DA_THANH_TOAN
    if hom_nay > han_thanh_toan(thang):
        return QUA_HAN
    return CHUA_THANH_TOAN


def thang_truoc(thang: str) -> str:
    nam, so_thang = kiem_tra_thang(thang)
    if so_thang == 1:
        return f"{nam - 1}-12"
    return f"{nam}-{so_thang - 1:02d}"


def dinh_dang_tien(so_tien: int | float | None) -> str:
    if so_tien is None:
        return "0 đ"
    return f"{int(so_tien):,}".replace(",", ".") + " đ"
