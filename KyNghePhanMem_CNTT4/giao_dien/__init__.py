"""Các lớp giao diện (boundary) của hệ thống."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from phongtro.nghiep_vu import dinh_dang_tien


def bang(du_lieu: list[dict], cot: dict[str, str], cot_tien: tuple[str, ...] = ()) -> None:
    """Hiển thị danh sách dạng bảng với tên cột tiếng Việt."""
    if not du_lieu:
        st.caption("Chưa có dữ liệu.")
        return
    df = pd.DataFrame(du_lieu)[list(cot)].rename(columns=cot)
    for c in cot_tien:
        df[cot[c]] = df[cot[c]].map(dinh_dang_tien)
    st.dataframe(df, hide_index=True, width="stretch")
