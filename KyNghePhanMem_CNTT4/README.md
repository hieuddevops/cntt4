# BÀI TẬP LỚN MÔN KỸ NGHỆ PHẦN MỀM

**Đề tài:** Phân tích, thiết kế và xây dựng phần mềm quản lý phòng trọ theo hướng đối tượng

**Nhóm 01**

**Thành viên nhóm:**

| STT | Lớp   | Mã sinh viên | Họ và tên        |
|:---:|:-----:|:------------:|------------------|
| 1   | CNTT4 | 26ACN021     | Đào Đức Hiếu     |
| 2   | CNTT4 | 26BCN009     | Trần Đức Hải     |
| 3   | CNTT4 | 26ACN020     | Nguyễn Văn Hiến  |
| 4   | CNTT4 | 26ACN001     | Nguyễn Bá Đạt    |
| 5   | CNTT4 | 26BCN010     | Hà Huy Hoàng     |
| 6   | CNTT4 | 26BCN011     | Trần Đăng Khoa   |

- **Dùng thử trực tuyến:** https://kynghephanmem-cntt4-n1.streamlit.app/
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

Bản Word không lưu trong repo; tạo từ `docs/BaoCao.md` bằng:

```bash
pip install python-docx pillow
python docs/ve_so_do.py     # vẽ lại sơ đồ Mermaid ra docs/hinh/ (cần Microsoft Edge trên Windows, chạy từ WSL)
python docs/xuat_word.py    # tạo docs/BaoCao.docx (không commit)
```

Mở file trong Word, nhấn chuột phải vào mục lục → **Update Field** để cập nhật số trang, rồi lưu lại trước khi đưa lên Google Drive (Google Docs không tự cập nhật mục lục kiểu Word).

## Triển khai lên web (Streamlit Community Cloud)

Ứng dụng đang chạy tại: **https://kynghephanmem-cntt4-n1.streamlit.app/** (tài khoản dùng thử như bảng ở trên).

Cấu hình trên share.streamlit.io: repo `hieuddevops/cntt4`, nhánh `main`, main file path `KyNghePhanMem_CNTT4/app.py`. Mỗi lần push lên `main`, Streamlit Cloud tự cập nhật ứng dụng.

Lưu ý: CSDL SQLite trên Streamlit Cloud trở về dữ liệu mẫu mỗi khi ứng dụng khởi động lại (sau khi deploy hoặc sau thời gian không có người dùng).
