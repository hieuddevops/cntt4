"""Lớp điều khiển: thực hiện các ca sử dụng, kết nối giao diện với CSDL."""

from __future__ import annotations

import hashlib
import hmac
import secrets
import sqlite3
from datetime import date
from pathlib import Path

from . import nghiep_vu as nv
from .csdl import ket_noi
from .nghiep_vu import LoiNghiepVu

TRANG_THAI_SU_CO = ("Mới", "Đang xử lý", "Đã xong")


def _bam_mat_khau(mat_khau: str, muoi: str) -> str:
    return hashlib.pbkdf2_hmac("sha256", mat_khau.encode(), muoi.encode(), 200_000).hex()


def _ngay(gia_tri: str | None) -> date | None:
    return date.fromisoformat(gia_tri) if gia_tri else None


class QuanLyPhongTro:
    def __init__(self, duong_dan: str | Path = ":memory:") -> None:
        self.conn: sqlite3.Connection = ket_noi(duong_dan)

    def _mot(self, sql: str, tham_so: tuple = ()) -> sqlite3.Row | None:
        return self.conn.execute(sql, tham_so).fetchone()

    def _nhieu(self, sql: str, tham_so: tuple = ()) -> list[dict]:
        return [dict(r) for r in self.conn.execute(sql, tham_so).fetchall()]

    # ------------------------------------------------------------ tài khoản
    def tao_tai_khoan(self, ten_dang_nhap: str, mat_khau: str) -> None:
        if len(mat_khau) < 6:
            raise LoiNghiepVu("Mật khẩu phải có ít nhất 6 ký tự.")
        muoi = secrets.token_hex(16)
        with self.conn:
            self.conn.execute(
                "INSERT OR REPLACE INTO tai_khoan VALUES (?, ?, ?)",
                (ten_dang_nhap, _bam_mat_khau(mat_khau, muoi), muoi),
            )

    def dang_nhap_chu_tro(self, ten_dang_nhap: str, mat_khau: str) -> bool:
        tk = self._mot("SELECT * FROM tai_khoan WHERE ten_dang_nhap = ?", (ten_dang_nhap,))
        if tk is None:
            return False
        return hmac.compare_digest(tk["mat_khau_bam"], _bam_mat_khau(mat_khau, tk["muoi"]))

    def dang_nhap_nguoi_thue(self, sdt: str, bon_so_cuoi_cccd: str) -> dict | None:
        """Người thuê đăng nhập bằng SĐT và 4 số cuối CCCD, chỉ khi còn hợp đồng hiệu lực."""
        bon_so = (bon_so_cuoi_cccd or "").strip()
        nt = self._mot("SELECT * FROM nguoi_thue WHERE sdt = ?", ((sdt or "").strip(),))
        if nt is None or len(bon_so) != 4 or not nt["cccd"].endswith(bon_so):
            return None
        hd = self.hop_dong_hieu_luc_cua_nguoi_thue(nt["id"])
        return None if hd is None else {**dict(nt), "hop_dong": hd}

    # ------------------------------------------------------------ cấu hình
    def lay_cau_hinh(self) -> dict[str, int]:
        cau_hinh = {
            "don_gia_dien": nv.DON_GIA_DIEN_MAC_DINH,
            "don_gia_nuoc": nv.DON_GIA_NUOC_MAC_DINH,
            "phi_dich_vu": nv.PHI_DICH_VU_MAC_DINH,
        }
        for r in self.conn.execute("SELECT khoa, gia_tri FROM cau_hinh"):
            cau_hinh[r["khoa"]] = r["gia_tri"]
        return cau_hinh

    def cap_nhat_cau_hinh(self, don_gia_dien: int, don_gia_nuoc: int, phi_dich_vu: int) -> None:
        if min(don_gia_dien, don_gia_nuoc, phi_dich_vu) < 0:
            raise LoiNghiepVu("Đơn giá và phí dịch vụ không được âm.")
        with self.conn:
            self.conn.executemany(
                "INSERT OR REPLACE INTO cau_hinh VALUES (?, ?)",
                [("don_gia_dien", don_gia_dien), ("don_gia_nuoc", don_gia_nuoc),
                 ("phi_dich_vu", phi_dich_vu)],
            )

    # ------------------------------------------------------------ phòng
    def them_phong(self, ma_phong: str, tang: int, dien_tich: float, gia_thue: int,
                   suc_chua: int, ghi_chu: str = "") -> None:
        ma_phong = (ma_phong or "").strip().upper()
        if not ma_phong:
            raise LoiNghiepVu("Mã phòng không được để trống.")
        if tang < 1 or dien_tich <= 0 or gia_thue <= 0 or suc_chua < 1:
            raise LoiNghiepVu("Tầng, diện tích, giá thuê và sức chứa phải là số dương.")
        if self._mot("SELECT 1 FROM phong WHERE ma_phong = ?", (ma_phong,)):
            raise LoiNghiepVu(f"Phòng {ma_phong} đã tồn tại.")
        with self.conn:
            self.conn.execute(
                "INSERT INTO phong (ma_phong, tang, dien_tich, gia_thue, suc_chua, ghi_chu)"
                " VALUES (?, ?, ?, ?, ?, ?)",
                (ma_phong, tang, dien_tich, gia_thue, suc_chua, ghi_chu),
            )

    def sua_phong(self, ma_phong: str, gia_thue: int, suc_chua: int, bao_tri: bool,
                  ghi_chu: str = "") -> None:
        if gia_thue <= 0 or suc_chua < 1:
            raise LoiNghiepVu("Giá thuê và sức chứa phải là số dương.")
        hd = self.hop_dong_hieu_luc_cua_phong(ma_phong)
        if hd and bao_tri:
            raise LoiNghiepVu("Phòng đang có người thuê, không thể chuyển sang bảo trì.")
        if hd and suc_chua < hd["so_nguoi"]:
            raise LoiNghiepVu(f"Phòng đang có {hd['so_nguoi']} người ở, sức chứa không được nhỏ hơn.")
        with self.conn:
            self.conn.execute(
                "UPDATE phong SET gia_thue = ?, suc_chua = ?, bao_tri = ?, ghi_chu = ?"
                " WHERE ma_phong = ?",
                (gia_thue, suc_chua, int(bao_tri), ghi_chu, ma_phong),
            )

    def xoa_phong(self, ma_phong: str) -> None:
        if self._mot("SELECT 1 FROM hop_dong WHERE ma_phong = ?", (ma_phong,)):
            raise LoiNghiepVu("Phòng đã có hợp đồng, không thể xóa (chỉ chuyển sang bảo trì).")
        with self.conn:
            self.conn.execute("DELETE FROM su_co WHERE ma_phong = ?", (ma_phong,))
            self.conn.execute("DELETE FROM phong WHERE ma_phong = ?", (ma_phong,))

    def danh_sach_phong(self) -> list[dict]:
        phong = self._nhieu(
            """SELECT p.*, hd.id AS hop_dong_id, hd.so_nguoi, nt.ho_ten AS nguoi_dai_dien
               FROM phong p
               LEFT JOIN hop_dong hd ON hd.ma_phong = p.ma_phong AND hd.hieu_luc = 1
               LEFT JOIN nguoi_thue nt ON nt.id = hd.nguoi_thue_id
               ORDER BY p.ma_phong"""
        )
        for p in phong:
            if p["hop_dong_id"]:
                p["trang_thai"] = "Đang thuê"
            elif p["bao_tri"]:
                p["trang_thai"] = "Bảo trì"
            else:
                p["trang_thai"] = "Trống"
        return phong

    def lay_phong(self, ma_phong: str) -> dict:
        p = self._mot("SELECT * FROM phong WHERE ma_phong = ?", (ma_phong,))
        if p is None:
            raise LoiNghiepVu(f"Không tìm thấy phòng {ma_phong}.")
        return dict(p)

    # ------------------------------------------------------------ người thuê
    def them_nguoi_thue(self, ho_ten: str, cccd: str, sdt: str, que_quan: str = "") -> int:
        ho_ten = (ho_ten or "").strip()
        if len(ho_ten) < 2:
            raise LoiNghiepVu("Họ tên không hợp lệ.")
        cccd = nv.kiem_tra_cccd(cccd)
        sdt = nv.kiem_tra_sdt(sdt)
        if self._mot("SELECT 1 FROM nguoi_thue WHERE cccd = ?", (cccd,)):
            raise LoiNghiepVu("Số CCCD đã có trong hệ thống.")
        if self._mot("SELECT 1 FROM nguoi_thue WHERE sdt = ?", (sdt,)):
            raise LoiNghiepVu("Số điện thoại đã có trong hệ thống.")
        with self.conn:
            cur = self.conn.execute(
                "INSERT INTO nguoi_thue (ho_ten, cccd, sdt, que_quan) VALUES (?, ?, ?, ?)",
                (ho_ten, cccd, sdt, que_quan.strip()),
            )
        return cur.lastrowid

    def danh_sach_nguoi_thue(self) -> list[dict]:
        return self._nhieu(
            """SELECT nt.*, hd.ma_phong FROM nguoi_thue nt
               LEFT JOIN hop_dong hd ON hd.nguoi_thue_id = nt.id AND hd.hieu_luc = 1
               ORDER BY nt.ho_ten"""
        )

    # ------------------------------------------------------------ hợp đồng
    def hop_dong_hieu_luc_cua_phong(self, ma_phong: str) -> dict | None:
        r = self._mot("SELECT * FROM hop_dong WHERE ma_phong = ? AND hieu_luc = 1", (ma_phong,))
        return dict(r) if r else None

    def hop_dong_hieu_luc_cua_nguoi_thue(self, nguoi_thue_id: int) -> dict | None:
        r = self._mot(
            "SELECT * FROM hop_dong WHERE nguoi_thue_id = ? AND hieu_luc = 1", (nguoi_thue_id,)
        )
        return dict(r) if r else None

    def lap_hop_dong(self, ma_phong: str, nguoi_thue_id: int, ngay_bat_dau: date,
                     so_nguoi: int, tien_coc: int, dien_dau: int, nuoc_dau: int) -> int:
        phong = self.lay_phong(ma_phong)
        if phong["bao_tri"]:
            raise LoiNghiepVu(f"Phòng {ma_phong} đang bảo trì.")
        if self.hop_dong_hieu_luc_cua_phong(ma_phong):
            raise LoiNghiepVu(f"Phòng {ma_phong} đang có hợp đồng hiệu lực.")
        if self._mot("SELECT 1 FROM nguoi_thue WHERE id = ?", (nguoi_thue_id,)) is None:
            raise LoiNghiepVu("Không tìm thấy người thuê.")
        if self.hop_dong_hieu_luc_cua_nguoi_thue(nguoi_thue_id):
            raise LoiNghiepVu("Người thuê này đang đứng tên một hợp đồng khác.")
        nv.kiem_tra_so_nguoi(so_nguoi, phong["suc_chua"])
        if tien_coc < 0 or dien_dau < 0 or nuoc_dau < 0:
            raise LoiNghiepVu("Tiền cọc và chỉ số đầu không được âm.")
        with self.conn:
            cur = self.conn.execute(
                """INSERT INTO hop_dong (ma_phong, nguoi_thue_id, ngay_bat_dau, gia_thue,
                   tien_coc, so_nguoi, dien_dau, nuoc_dau) VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                (ma_phong, nguoi_thue_id, ngay_bat_dau.isoformat(), phong["gia_thue"],
                 tien_coc, so_nguoi, dien_dau, nuoc_dau),
            )
        return cur.lastrowid

    def ket_thuc_hop_dong(self, hop_dong_id: int, ngay_ket_thuc: date) -> None:
        hd = self._mot("SELECT * FROM hop_dong WHERE id = ? AND hieu_luc = 1", (hop_dong_id,))
        if hd is None:
            raise LoiNghiepVu("Hợp đồng không tồn tại hoặc đã kết thúc.")
        if ngay_ket_thuc < date.fromisoformat(hd["ngay_bat_dau"]):
            raise LoiNghiepVu("Ngày kết thúc phải sau ngày bắt đầu.")
        with self.conn:
            self.conn.execute(
                "UPDATE hop_dong SET ngay_ket_thuc = ?, hieu_luc = 0 WHERE id = ?",
                (ngay_ket_thuc.isoformat(), hop_dong_id),
            )

    def danh_sach_hop_dong(self, chi_hieu_luc: bool = False) -> list[dict]:
        dieu_kien = "WHERE hd.hieu_luc = 1" if chi_hieu_luc else ""
        return self._nhieu(
            f"""SELECT hd.*, nt.ho_ten, nt.sdt FROM hop_dong hd
                JOIN nguoi_thue nt ON nt.id = hd.nguoi_thue_id {dieu_kien}
                ORDER BY hd.hieu_luc DESC, hd.ma_phong"""
        )

    # ------------------------------------------------------------ chỉ số điện nước
    def chi_so_cu(self, ma_phong: str, thang: str) -> tuple[int, int]:
        """Chỉ số đầu kỳ của tháng `thang`.

        Lấy chỉ số mới của lần ghi gần nhất trước tháng đó (trong thời gian hợp đồng
        đang hiệu lực); nếu chưa có thì lấy chỉ số đầu ghi trong hợp đồng.
        """
        hd = self.hop_dong_hieu_luc_cua_phong(ma_phong)
        if hd is None:
            raise LoiNghiepVu(f"Phòng {ma_phong} không có hợp đồng hiệu lực.")
        thang_bat_dau = hd["ngay_bat_dau"][:7]
        r = self._mot(
            """SELECT dien_moi, nuoc_moi FROM chi_so
               WHERE ma_phong = ? AND thang < ? AND thang >= ?
               ORDER BY thang DESC LIMIT 1""",
            (ma_phong, thang, thang_bat_dau),
        )
        return (r["dien_moi"], r["nuoc_moi"]) if r else (hd["dien_dau"], hd["nuoc_dau"])

    def ghi_chi_so(self, ma_phong: str, thang: str, dien_moi: int, nuoc_moi: int) -> None:
        nv.kiem_tra_thang(thang)
        hd = self.hop_dong_hieu_luc_cua_phong(ma_phong)
        if hd is None:
            raise LoiNghiepVu(f"Phòng {ma_phong} không có hợp đồng hiệu lực.")
        if thang < hd["ngay_bat_dau"][:7]:
            raise LoiNghiepVu("Tháng ghi chỉ số trước thời điểm bắt đầu hợp đồng.")
        if self._mot(
            "SELECT 1 FROM hoa_don WHERE hop_dong_id = ? AND thang = ?", (hd["id"], thang)
        ):
            raise LoiNghiepVu(f"Tháng {thang} đã lập hóa đơn, không thể sửa chỉ số.")
        dien_cu, nuoc_cu = self.chi_so_cu(ma_phong, thang)
        nv.kiem_tra_chi_so(dien_cu, dien_moi, "Chỉ số điện")
        nv.kiem_tra_chi_so(nuoc_cu, nuoc_moi, "Chỉ số nước")
        with self.conn:
            self.conn.execute(
                """INSERT INTO chi_so (ma_phong, thang, dien_cu, dien_moi, nuoc_cu, nuoc_moi)
                   VALUES (?, ?, ?, ?, ?, ?)
                   ON CONFLICT (ma_phong, thang) DO UPDATE SET
                   dien_cu = excluded.dien_cu, dien_moi = excluded.dien_moi,
                   nuoc_cu = excluded.nuoc_cu, nuoc_moi = excluded.nuoc_moi""",
                (ma_phong, thang, dien_cu, dien_moi, nuoc_cu, nuoc_moi),
            )

    def danh_sach_chi_so(self, thang: str) -> list[dict]:
        return self._nhieu("SELECT * FROM chi_so WHERE thang = ? ORDER BY ma_phong", (thang,))

    # ------------------------------------------------------------ hóa đơn
    def lap_hoa_don(self, hop_dong_id: int, thang: str) -> int:
        nv.kiem_tra_thang(thang)
        hd = self._mot("SELECT * FROM hop_dong WHERE id = ?", (hop_dong_id,))
        if hd is None:
            raise LoiNghiepVu("Không tìm thấy hợp đồng.")
        if self._mot(
            "SELECT 1 FROM hoa_don WHERE hop_dong_id = ? AND thang = ?", (hop_dong_id, thang)
        ):
            raise LoiNghiepVu(f"Phòng {hd['ma_phong']} đã có hóa đơn tháng {thang}.")
        cs = self._mot(
            "SELECT * FROM chi_so WHERE ma_phong = ? AND thang = ?", (hd["ma_phong"], thang)
        )
        if cs is None:
            raise LoiNghiepVu(f"Phòng {hd['ma_phong']} chưa ghi chỉ số điện nước tháng {thang}.")
        ch = self.lay_cau_hinh()
        ct = nv.tinh_hoa_don(
            gia_thue=hd["gia_thue"], thang=thang,
            ngay_bat_dau=date.fromisoformat(hd["ngay_bat_dau"]),
            ngay_ket_thuc=_ngay(hd["ngay_ket_thuc"]),
            dien_cu=cs["dien_cu"], dien_moi=cs["dien_moi"],
            nuoc_cu=cs["nuoc_cu"], nuoc_moi=cs["nuoc_moi"],
            don_gia_dien=ch["don_gia_dien"], don_gia_nuoc=ch["don_gia_nuoc"],
            phi_dich_vu=ch["phi_dich_vu"],
        )
        with self.conn:
            cur = self.conn.execute(
                """INSERT INTO hoa_don (hop_dong_id, thang, tien_phong, so_dien, tien_dien,
                   so_nuoc, tien_nuoc, phi_dich_vu, tong_tien) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (hop_dong_id, thang, ct.tien_phong, ct.so_dien, ct.tien_dien,
                 ct.so_nuoc, ct.tien_nuoc, ct.phi_dich_vu, ct.tong),
            )
        return cur.lastrowid

    def lap_hoa_don_ca_thang(self, thang: str) -> tuple[list[str], list[str]]:
        """Lập hóa đơn cho mọi hợp đồng hiệu lực; trả về (phòng thành công, lỗi)."""
        thanh_cong, loi = [], []
        for hd in self.danh_sach_hop_dong(chi_hieu_luc=True):
            try:
                self.lap_hoa_don(hd["id"], thang)
                thanh_cong.append(hd["ma_phong"])
            except LoiNghiepVu as e:
                loi.append(str(e))
        return thanh_cong, loi

    def danh_sach_hoa_don(self, thang: str | None = None, hop_dong_id: int | None = None,
                          hom_nay: date | None = None) -> list[dict]:
        dieu_kien, tham_so = [], []
        if thang:
            dieu_kien.append("hd2.thang = ?")
            tham_so.append(thang)
        if hop_dong_id:
            dieu_kien.append("hd2.hop_dong_id = ?")
            tham_so.append(hop_dong_id)
        where = ("WHERE " + " AND ".join(dieu_kien)) if dieu_kien else ""
        ds = self._nhieu(
            f"""SELECT hd2.*, hd.ma_phong, nt.ho_ten FROM hoa_don hd2
                JOIN hop_dong hd ON hd.id = hd2.hop_dong_id
                JOIN nguoi_thue nt ON nt.id = hd.nguoi_thue_id
                {where} ORDER BY hd2.thang DESC, hd.ma_phong""",
            tuple(tham_so),
        )
        hom_nay = hom_nay or date.today()
        for h in ds:
            h["trang_thai"] = nv.trang_thai_hoa_don(bool(h["da_thanh_toan"]), h["thang"], hom_nay)
            h["han_thanh_toan"] = nv.han_thanh_toan(h["thang"]).isoformat()
        return ds

    def xac_nhan_thanh_toan(self, hoa_don_id: int, ngay: date | None = None) -> None:
        h = self._mot("SELECT * FROM hoa_don WHERE id = ?", (hoa_don_id,))
        if h is None:
            raise LoiNghiepVu("Không tìm thấy hóa đơn.")
        if h["da_thanh_toan"]:
            raise LoiNghiepVu("Hóa đơn đã được thanh toán trước đó.")
        with self.conn:
            self.conn.execute(
                "UPDATE hoa_don SET da_thanh_toan = 1, ngay_thanh_toan = ? WHERE id = ?",
                ((ngay or date.today()).isoformat(), hoa_don_id),
            )

    # ------------------------------------------------------------ sự cố
    def bao_su_co(self, ma_phong: str, nguoi_thue_id: int | None, mo_ta: str,
                  ngay: date | None = None) -> int:
        mo_ta = (mo_ta or "").strip()
        if len(mo_ta) < 5:
            raise LoiNghiepVu("Vui lòng mô tả sự cố rõ hơn (ít nhất 5 ký tự).")
        self.lay_phong(ma_phong)
        with self.conn:
            cur = self.conn.execute(
                "INSERT INTO su_co (ma_phong, nguoi_thue_id, mo_ta, ngay_bao) VALUES (?, ?, ?, ?)",
                (ma_phong, nguoi_thue_id, mo_ta, (ngay or date.today()).isoformat()),
            )
        return cur.lastrowid

    def cap_nhat_su_co(self, su_co_id: int, trang_thai: str) -> None:
        if trang_thai not in TRANG_THAI_SU_CO:
            raise LoiNghiepVu("Trạng thái sự cố không hợp lệ.")
        with self.conn:
            self.conn.execute("UPDATE su_co SET trang_thai = ? WHERE id = ?", (trang_thai, su_co_id))

    def danh_sach_su_co(self, ma_phong: str | None = None) -> list[dict]:
        where, tham_so = ("WHERE sc.ma_phong = ?", (ma_phong,)) if ma_phong else ("", ())
        return self._nhieu(
            f"""SELECT sc.*, nt.ho_ten FROM su_co sc
                LEFT JOIN nguoi_thue nt ON nt.id = sc.nguoi_thue_id
                {where} ORDER BY sc.ngay_bao DESC, sc.id DESC""",
            tham_so,
        )

    # ------------------------------------------------------------ báo cáo
    def bao_cao_doanh_thu(self) -> list[dict]:
        return self._nhieu(
            """SELECT thang,
                      SUM(tong_tien) AS phai_thu,
                      SUM(CASE WHEN da_thanh_toan = 1 THEN tong_tien ELSE 0 END) AS da_thu,
                      SUM(CASE WHEN da_thanh_toan = 0 THEN tong_tien ELSE 0 END) AS con_no,
                      SUM(tien_dien) AS tien_dien, SUM(tien_nuoc) AS tien_nuoc
               FROM hoa_don GROUP BY thang ORDER BY thang"""
        )

    def tong_quan(self, hom_nay: date | None = None) -> dict:
        phong = self.danh_sach_phong()
        hoa_don = self.danh_sach_hoa_don(hom_nay=hom_nay)
        return {
            "tong_phong": len(phong),
            "dang_thue": sum(p["trang_thai"] == "Đang thuê" for p in phong),
            "trong": sum(p["trang_thai"] == "Trống" for p in phong),
            "bao_tri": sum(p["trang_thai"] == "Bảo trì" for p in phong),
            "cong_no": sum(h["tong_tien"] for h in hoa_don if not h["da_thanh_toan"]),
            "hoa_don_qua_han": sum(h["trang_thai"] == nv.QUA_HAN for h in hoa_don),
            "su_co_moi": sum(s["trang_thai"] != "Đã xong" for s in self.danh_sach_su_co()),
        }
