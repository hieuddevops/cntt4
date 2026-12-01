"""Dữ liệu mẫu để chạy thử (tên, số CCCD, SĐT đều là giả)."""

from __future__ import annotations

from datetime import date

from . import nghiep_vu as nv
from .dich_vu import QuanLyPhongTro

TAI_KHOAN_MAU = ("chutro", "chutro123")


def _thang_lui(hom_nay: date, so_thang: int) -> str:
    thang = f"{hom_nay.year}-{hom_nay.month:02d}"
    for _ in range(so_thang):
        thang = nv.thang_truoc(thang)
    return thang


def nap_du_lieu_mau(ql: QuanLyPhongTro, hom_nay: date | None = None) -> bool:
    """Nạp dữ liệu mẫu nếu CSDL còn trống. Trả về True nếu đã nạp."""
    if ql.danh_sach_phong():
        return False
    hom_nay = hom_nay or date.today()
    t2, t1 = _thang_lui(hom_nay, 2), _thang_lui(hom_nay, 1)  # hai tháng gần nhất

    ql.tao_tai_khoan(*TAI_KHOAN_MAU)
    for ma, tang, dt, gia, sc in [
        ("P101", 1, 20, 2_500_000, 2), ("P102", 1, 25, 3_000_000, 3),
        ("P201", 2, 20, 2_600_000, 2), ("P202", 2, 30, 3_500_000, 4),
        ("P301", 3, 18, 2_200_000, 2), ("P302", 3, 25, 3_000_000, 3),
    ]:
        ql.them_phong(ma, tang, dt, gia, sc)
    ql.sua_phong("P302", 3_000_000, 3, bao_tri=True, ghi_chu="Sửa trần thấm nước")

    nguoi = [
        ("Nguyễn Văn An", "001203001234", "0912000001", "Nam Định"),
        ("Trần Thị Bình", "001303005678", "0912000002", "Thái Bình"),
        ("Lê Minh Cường", "001203009012", "0912000003", "Hà Nam"),
        ("Phạm Thu Dung", "001303003456", "0912000004", "Ninh Bình"),
    ]
    ids = [ql.them_nguoi_thue(*n) for n in nguoi]

    y2, m2 = nv.kiem_tra_thang(t2)
    y1, m1 = nv.kiem_tra_thang(t1)
    hop_dong = [
        ("P101", ids[0], date(y2, m2, 1), 2, 2_500_000, 1200, 340),
        ("P102", ids[1], date(y2, m2, 1), 3, 3_000_000, 860, 120),
        ("P201", ids[2], date(y2, m2, 1), 1, 2_600_000, 2040, 510),
        ("P202", ids[3], date(y1, m1, 15), 4, 3_500_000, 500, 75),  # vào ở giữa tháng
    ]
    hd_ids = [ql.lap_hop_dong(ma, nt, bd, sn, coc, d, n) for ma, nt, bd, sn, coc, d, n in hop_dong]

    for ma, d2, n2, d1, n1 in [
        ("P101", 1295, 348, 1402, 357), ("P102", 1001, 133, 1150, 147),
        ("P201", 2110, 516, 2195, 522),
    ]:
        ql.ghi_chi_so(ma, t2, d2, n2)
        ql.ghi_chi_so(ma, t1, d1, n1)
    ql.ghi_chi_so("P202", t1, 610, 84)

    ql.lap_hoa_don_ca_thang(t2)
    ql.lap_hoa_don_ca_thang(t1)
    for h in ql.danh_sach_hoa_don(thang=t2):
        if h["ma_phong"] != "P201":  # để P201 nợ tiền tháng t2 (đã quá hạn)
            ql.xac_nhan_thanh_toan(h["id"], date(y1, m1, 5))
    ql.xac_nhan_thanh_toan(ql.danh_sach_hoa_don(thang=t1, hop_dong_id=hd_ids[0])[0]["id"], hom_nay)

    ql.bao_su_co("P101", ids[0], "Vòi sen nhà tắm bị rò nước", date(y1, m1, 20))
    ql.bao_su_co("P201", ids[2], "Điều hòa không lạnh, kêu to", hom_nay)
    ql.cap_nhat_su_co(1, "Đã xong")
    return True
