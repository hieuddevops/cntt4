"""Kết nối SQLite và lược đồ CSDL (các lớp thực thể được lưu thành bảng)."""

from __future__ import annotations

import sqlite3
from pathlib import Path

LUOC_DO = """
CREATE TABLE IF NOT EXISTS tai_khoan (
    ten_dang_nhap TEXT PRIMARY KEY,
    mat_khau_bam  TEXT NOT NULL,
    muoi          TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS cau_hinh (
    khoa    TEXT PRIMARY KEY,
    gia_tri INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS phong (
    ma_phong  TEXT PRIMARY KEY,
    tang      INTEGER NOT NULL CHECK (tang >= 1),
    dien_tich REAL    NOT NULL CHECK (dien_tich > 0),
    gia_thue  INTEGER NOT NULL CHECK (gia_thue > 0),
    suc_chua  INTEGER NOT NULL CHECK (suc_chua >= 1),
    bao_tri   INTEGER NOT NULL DEFAULT 0,
    ghi_chu   TEXT
);

CREATE TABLE IF NOT EXISTS nguoi_thue (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    ho_ten   TEXT NOT NULL,
    cccd     TEXT NOT NULL UNIQUE,
    sdt      TEXT NOT NULL UNIQUE,
    que_quan TEXT
);

CREATE TABLE IF NOT EXISTS hop_dong (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    ma_phong      TEXT    NOT NULL REFERENCES phong(ma_phong),
    nguoi_thue_id INTEGER NOT NULL REFERENCES nguoi_thue(id),
    ngay_bat_dau  TEXT    NOT NULL,
    ngay_ket_thuc TEXT,
    gia_thue      INTEGER NOT NULL,
    tien_coc      INTEGER NOT NULL DEFAULT 0,
    so_nguoi      INTEGER NOT NULL,
    dien_dau      INTEGER NOT NULL DEFAULT 0,
    nuoc_dau      INTEGER NOT NULL DEFAULT 0,
    hieu_luc      INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS chi_so (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    ma_phong TEXT    NOT NULL REFERENCES phong(ma_phong),
    thang    TEXT    NOT NULL,
    dien_cu  INTEGER NOT NULL,
    dien_moi INTEGER NOT NULL,
    nuoc_cu  INTEGER NOT NULL,
    nuoc_moi INTEGER NOT NULL,
    UNIQUE (ma_phong, thang)
);

CREATE TABLE IF NOT EXISTS hoa_don (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    hop_dong_id     INTEGER NOT NULL REFERENCES hop_dong(id),
    thang           TEXT    NOT NULL,
    tien_phong      INTEGER NOT NULL,
    so_dien         INTEGER NOT NULL,
    tien_dien       INTEGER NOT NULL,
    so_nuoc         INTEGER NOT NULL,
    tien_nuoc       INTEGER NOT NULL,
    phi_dich_vu     INTEGER NOT NULL,
    tong_tien       INTEGER NOT NULL,
    da_thanh_toan   INTEGER NOT NULL DEFAULT 0,
    ngay_thanh_toan TEXT,
    UNIQUE (hop_dong_id, thang)
);

CREATE TABLE IF NOT EXISTS su_co (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    ma_phong      TEXT    NOT NULL REFERENCES phong(ma_phong),
    nguoi_thue_id INTEGER REFERENCES nguoi_thue(id),
    mo_ta         TEXT    NOT NULL,
    ngay_bao      TEXT    NOT NULL,
    trang_thai    TEXT    NOT NULL DEFAULT 'Mới'
);
"""


def ket_noi(duong_dan: str | Path) -> sqlite3.Connection:
    if str(duong_dan) != ":memory:":
        Path(duong_dan).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(duong_dan, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(LUOC_DO)
    return conn
