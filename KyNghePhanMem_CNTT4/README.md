# BÀI TẬP LỚN MÔN KỸ NGHỆ PHẦN MỀM

**Đề tài:** Phân tích, thiết kế và xây dựng phần mềm quản lý phòng trọ theo hướng đối tượng

**Sinh viên:** Đào Đức Hiếu — **Mã sinh viên:** 26ACN021

- Báo cáo: [docs/BaoCao.md](docs/BaoCao.md) (6 chương theo bài giảng: khảo sát, phân tích yêu cầu, thiết kế, lập trình, kiểm thử, bảo trì)
- Phần mềm: ứng dụng web Python + Streamlit + SQLite

## Cấu trúc thư mục

```
app.py                 Điểm vào: đăng nhập, điều hướng theo vai trò
giao_dien/             Tầng giao diện (chủ trọ, người thuê)
phongtro/
├── nghiep_vu.py       Quy tắc nghiệp vụ: tính tiền, kiểm tra dữ liệu
├── dich_vu.py         Lớp điều khiển QuanLyPhongTro (các ca sử dụng)
├── csdl.py            Lược đồ CSDL SQLite
└── du_lieu_mau.py     Dữ liệu mẫu chạy thử
tests/                 55 ca kiểm thử tự động (đơn vị, tích hợp, hệ thống)
docs/BaoCao.md         Báo cáo
```

## Cài đặt và chạy (Python 3.10 trở lên)

```bash
cd KyNghePhanMem_CNTT4
python -m venv .venv
# Windows:      .venv\Scripts\activate
# Linux/macOS:  source .venv/bin/activate
pip install -r requirements.txt

streamlit run app.py      # mở http://localhost:8501
python -m pytest          # chạy kiểm thử
```

Lần chạy đầu, ứng dụng tự tạo `data/phongtro.db` với dữ liệu mẫu (6 phòng, 4 người thuê, hóa đơn 2 tháng gần nhất). Xóa tệp này để tạo lại dữ liệu mẫu từ đầu.

| Vai trò | Đăng nhập dùng thử |
|---|---|
| Chủ trọ | `chutro` / `chutro123` |
| Người thuê | SĐT `0912000001`, 4 số cuối CCCD `1234` |

## Chức năng

**Chủ trọ:** tổng quan và sơ đồ phòng · quản lý phòng · người thuê · lập/kết thúc hợp đồng · ghi chỉ số điện nước (tự lấy chỉ số cũ) · lập hóa đơn cả tháng (tính tiền phòng theo ngày khi vào/ra giữa tháng) · xác nhận thanh toán · theo dõi nợ quá hạn · xử lý sự cố · báo cáo doanh thu · cấu hình đơn giá.

**Người thuê:** xem thông tin phòng · xem hóa đơn và số tiền còn nợ · báo sự cố.

## Xuất báo cáo ra Word

Bản Word có sẵn ở [docs/BaoCao.docx](docs/BaoCao.docx). Sau khi sửa `docs/BaoCao.md`, tạo lại bằng:

```bash
pip install python-docx pillow
python docs/ve_so_do.py     # vẽ lại sơ đồ Mermaid ra docs/hinh/ (cần Microsoft Edge trên Windows, chạy từ WSL)
python docs/xuat_word.py    # tạo docs/BaoCao.docx
```

Mở file trong Word, nhấn chuột phải vào mục lục → **Update Field** để cập nhật số trang.

## Triển khai lên web (Streamlit Community Cloud)

1. Vào https://share.streamlit.io → **Create app** → chọn repo `hieuddevops/cntt4`, nhánh `main`.
2. **Main file path:** `KyNghePhanMem_CNTT4/app.py` → **Deploy**.

Lưu ý: CSDL SQLite trên Streamlit Cloud được tạo lại (về dữ liệu mẫu) mỗi khi ứng dụng khởi động lại.
