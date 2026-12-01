"""Kiểm thử hệ thống qua giao diện bằng Streamlit AppTest (báo cáo, mục 5.5)."""

from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).parent.parent / "app.py")


@pytest.fixture
def at(tmp_path, monkeypatch):
    monkeypatch.setenv("PHONGTRO_DB", str(tmp_path / "test.db"))
    app = AppTest.from_file(APP, default_timeout=30)
    app.run()
    return app


def _dang_nhap_chu_tro(at, mat_khau="chutro123"):
    at.text_input[0].input("chutro")
    at.text_input[1].input(mat_khau)
    at.button[0].click().run()


def test_ST01_sai_mat_khau(at):
    _dang_nhap_chu_tro(at, "sai_mat_khau")
    assert any("Sai tên đăng nhập" in e.value for e in at.error)


def test_ST02_chu_tro_xem_moi_trang(at):
    _dang_nhap_chu_tro(at)
    assert not at.exception
    for trang in at.sidebar.radio[0].options:
        at.sidebar.radio[0].set_value(trang).run()
        assert not at.exception, trang
        assert at.header[0].value


def test_ST03_nguoi_thue_dang_nhap_va_xem_hoa_don(at):
    at.text_input[2].input("0912000001")
    at.text_input[3].input("1234")
    at.button[1].click().run()
    assert not at.exception
    at.sidebar.radio[0].set_value("Hóa đơn").run()
    assert at.header[0].value == "Hóa đơn của tôi"
