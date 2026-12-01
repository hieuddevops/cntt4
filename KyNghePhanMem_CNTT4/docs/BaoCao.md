# BÀI TẬP LỚN MÔN KỸ NGHỆ PHẦN MỀM

**Đề tài:** Phân tích, thiết kế và xây dựng phần mềm quản lý phòng trọ theo hướng đối tượng

**Nhóm thực hiện:** Nhóm 01 — **Lớp:** CNTT4

**Giảng viên hướng dẫn:** ……………………………

| STT | Họ và tên | Mã sinh viên |
|:---:|---|:---:|
| 1 | Đào Đức Hiếu | 26ACN021 |
| 2 | Trần Đức Hải | 26BCN009 |
| 3 | Nguyễn Văn Hiến | 26ACN020 |
| 4 | Nguyễn Bá Đạt | 26ACN001 |
| 5 | Hà Huy Hoàng | 26BCN010 |
| 6 | Trần Đăng Khoa | 26BCN011 |

**Dùng thử trực tuyến:** https://kynghephanmem-cntt4-n1.streamlit.app/

**Trường Đại học Kinh doanh và Công nghệ Hà Nội — Khoa Công nghệ thông tin**

---

## MỤC LỤC

- [Lời nói đầu](#lời-nói-đầu)
- [Chương 1. Khảo sát và mô hình nghiệp vụ](#chương-1-khảo-sát-và-mô-hình-nghiệp-vụ)
- [Chương 2. Phân tích và đặc tả yêu cầu phần mềm](#chương-2-phân-tích-và-đặc-tả-yêu-cầu-phần-mềm)
- [Chương 3. Thiết kế phần mềm](#chương-3-thiết-kế-phần-mềm)
- [Chương 4. Lập trình](#chương-4-lập-trình)
- [Chương 5. Kiểm thử phần mềm](#chương-5-kiểm-thử-phần-mềm)
- [Chương 6. Bảo trì phần mềm](#chương-6-bảo-trì-phần-mềm)
- [Kết luận](#kết-luận)
- [Tài liệu tham khảo](#tài-liệu-tham-khảo)

---

## Lời nói đầu

Ở các khu vực gần trường đại học tại Hà Nội, phần lớn sinh viên và người lao động thuê phòng trong các khu trọ do hộ gia đình tự quản lý. Chủ trọ thường ghi chép hợp đồng, chỉ số điện nước và tiền thu hằng tháng trong sổ tay, rồi nhắn tin báo tiền cho từng phòng qua Zalo. Cách làm này dễ tính nhầm tiền điện nước, khó biết phòng nào còn nợ, và khi người thuê thắc mắc thì chủ trọ phải lật lại sổ cũ.

Từ thực tế đó, nhóm em chọn đề tài **"Phân tích, thiết kế và xây dựng phần mềm quản lý phòng trọ"**. Bài làm đi theo đúng tiến trình kỹ nghệ phần mềm đã học: khảo sát nghiệp vụ, phân tích và đặc tả yêu cầu, thiết kế, lập trình, kiểm thử và bảo trì. Phần mềm được phân tích, thiết kế theo hướng đối tượng với ngôn ngữ mô hình hóa UML, và được cài đặt thành một ứng dụng web chạy được bằng Python.

Báo cáo gồm sáu chương, ứng với sáu chương của bài giảng:

1. **Khảo sát và mô hình nghiệp vụ**: bài toán, hồ sơ thu thập được, tác nhân, quy trình và quy tắc nghiệp vụ.
2. **Phân tích và đặc tả yêu cầu**: yêu cầu chức năng, phi chức năng, ca sử dụng, mô hình khái niệm.
3. **Thiết kế**: kiến trúc, thiết kế ca sử dụng, biểu đồ lớp, biểu đồ tuần tự, CSDL, giao diện.
4. **Lập trình**: công cụ, cấu trúc mã nguồn, phong cách lập trình, lập trình tránh lỗi.
5. **Kiểm thử**: kế hoạch, kiểm thử hộp đen, hộp trắng, tích hợp và hệ thống.
6. **Bảo trì**: các loại bảo trì áp dụng cho hệ thống và hướng phát triển.

Mã nguồn đi kèm nằm trong thư mục `KyNghePhanMem_CNTT4/`; hướng dẫn chạy ở tệp `README.md`. Ứng dụng đã được triển khai lên Streamlit Community Cloud tại https://kynghephanmem-cntt4-n1.streamlit.app/ để thầy cô và các bạn dùng thử trực tiếp trên trình duyệt.

---

## Chương 1. Khảo sát và mô hình nghiệp vụ

### 1.1. Mô tả bài toán

Khu trọ được khảo sát là một nhà 3 tầng có 6 phòng cho thuê, mỗi tầng 2 phòng, diện tích 18–30 m², giá thuê 2,2–3,5 triệu đồng/tháng. Chủ nhà trực tiếp quản lý, không thuê nhân viên.

Công việc của chủ trọ diễn ra như sau:

- **Cho thuê phòng.** Khi có người hỏi thuê, chủ trọ dẫn xem phòng trống. Nếu đồng ý, hai bên làm hợp đồng: người đại diện thuê phòng đưa CCCD để chủ trọ ghi thông tin, đặt cọc (thường bằng một tháng tiền phòng), hai bên cùng chốt số công tơ điện và đồng hồ nước tại ngày nhận phòng. Mỗi phòng có một người đứng tên hợp đồng và ghi rõ số người ở, không vượt quá sức chứa của phòng.
- **Ghi điện nước và thu tiền hằng tháng.** Cuối mỗi tháng, chủ trọ đi ghi chỉ số công tơ điện và đồng hồ nước của từng phòng. Tiền phải nộp gồm: tiền phòng, tiền điện (số điện × giá điện), tiền nước (số khối × giá nước) và phí dịch vụ (rác, wifi). Người vào ở hoặc trả phòng giữa tháng thì chỉ trả tiền phòng theo số ngày ở. Chủ trọ nhắn tiền cho từng phòng; người thuê nộp tiền mặt hoặc chuyển khoản **chậm nhất ngày 10 của tháng sau**.
- **Xử lý sự cố.** Khi có hỏng hóc (vòi nước rò, điều hòa hỏng, bóng đèn cháy…), người thuê báo cho chủ trọ, chủ trọ gọi thợ sửa và báo lại.
- **Trả phòng.** Người thuê báo trước, chủ trọ chốt số điện nước ngày trả phòng, thu tiền tháng cuối, trả cọc và kết thúc hợp đồng. Phòng trở lại trạng thái trống. Phòng cần sửa lớn thì tạm ngưng cho thuê (bảo trì).
- **Theo dõi thu chi.** Cuối tháng chủ trọ cộng sổ để biết đã thu bao nhiêu, còn phòng nào nợ.

**Vấn đề hiện tại:** tính tay dễ nhầm (nhất là tiền phòng theo ngày); chỉ số cũ phải lật sổ tháng trước; không có danh sách nợ quá hạn; người thuê không tự xem được hóa đơn và lịch sử nộp tiền; báo sự cố qua tin nhắn dễ bị trôi.

### 1.2. Các hồ sơ dữ liệu thu thập được

**a) Hợp đồng thuê phòng**

| HỢP ĐỒNG THUÊ PHÒNG Số: …… | |
|---|---|
| Phòng | ……   Giá thuê: …… đ/tháng |
| Người đại diện | Họ tên: …… CCCD: …… SĐT: …… Quê quán: …… |
| Ngày bắt đầu | ……/……/…… Số người ở: …… |
| Tiền đặt cọc | …… đ |
| Chỉ số khi nhận phòng | Điện: …… kWh   Nước: …… m³ |

**b) Sổ ghi chỉ số điện nước (mỗi tháng một trang)**

| Phòng | Điện cũ | Điện mới | Số điện | Nước cũ | Nước mới | Số nước |
|---|---|---|---|---|---|---|
| P101 | 1295 | 1402 | 107 | 348 | 357 | 9 |

**c) Phiếu báo tiền phòng**

| PHIẾU BÁO TIỀN PHÒNG — Tháng …… — Phòng …… | |
|---|---|
| Tiền phòng | …… đ |
| Tiền điện | …… số × …… đ = …… đ |
| Tiền nước | …… khối × …… đ = …… đ |
| Phí dịch vụ | …… đ |
| **Tổng cộng** | …… đ — Hạn nộp: 10/……/…… |

**d) Sổ thu tiền**

| Tháng | Phòng | Số tiền | Ngày nộp | Ghi chú |
|---|---|---|---|---|

### 1.3. Các tác nhân nghiệp vụ

| Tác nhân | Mô tả |
|---|---|
| Chủ trọ | Quản lý phòng, lập hợp đồng, ghi điện nước, tính và thu tiền, xử lý sự cố, theo dõi doanh thu. |
| Người thuê | Người đứng tên hợp đồng của một phòng. Nộp tiền hằng tháng, báo sự cố, hỏi lại tiền các tháng trước. |
| Người hỏi thuê | Người đến xem phòng; trở thành người thuê khi ký hợp đồng. Không tương tác với hệ thống. |

### 1.4. Quy trình nghiệp vụ

**a) Quy trình cho thuê phòng**

```mermaid
flowchart TD
    A([Người hỏi thuê đến xem phòng]) --> B{Còn phòng trống<br/>phù hợp?}
    B -- Không --> Z([Kết thúc])
    B -- Có --> C[Chủ trọ ghi thông tin người thuê từ CCCD]
    C --> D{Số người ở<br/>≤ sức chứa?}
    D -- Không --> B
    D -- Có --> E[Thu tiền đặt cọc]
    E --> F[Chốt chỉ số điện, nước khi nhận phòng]
    F --> G[Lập hợp đồng, phòng chuyển sang Đang thuê]
    G --> Z2([Kết thúc])
```

**b) Quy trình thu tiền hằng tháng**

```mermaid
flowchart TD
    A([Cuối tháng]) --> B[Chủ trọ ghi chỉ số điện nước từng phòng]
    B --> C[Tính tiền phòng, điện, nước, dịch vụ]
    C --> D[Gửi phiếu báo tiền cho người thuê]
    D --> E{Người thuê nộp<br/>trước ngày 10?}
    E -- Có --> F[Chủ trọ ghi vào sổ thu]
    E -- Không --> G[Nhắc nợ quá hạn] --> E
    F --> H([Kết thúc])
```

### 1.5. Các thực thể nghiệp vụ

| TT | Thực thể | Mô tả | Các thuộc tính |
|---|---|---|---|
| 1 | Phòng | Một phòng cho thuê trong khu trọ | Mã phòng, tầng, diện tích, giá thuê, sức chứa, đang bảo trì, ghi chú |
| 2 | Người thuê | Người đứng tên hợp đồng | Mã, họ tên, số CCCD, số điện thoại, quê quán |
| 3 | Hợp đồng | Thỏa thuận thuê một phòng | Số hợp đồng, phòng, người thuê, ngày bắt đầu, ngày kết thúc, giá thuê, tiền cọc, số người ở, chỉ số điện đầu, chỉ số nước đầu, còn hiệu lực |
| 4 | Chỉ số điện nước | Số liệu ghi một phòng trong một tháng | Phòng, tháng, điện cũ, điện mới, nước cũ, nước mới |
| 5 | Hóa đơn | Tiền phải nộp của một hợp đồng trong một tháng | Số hóa đơn, hợp đồng, tháng, tiền phòng, số điện, tiền điện, số nước, tiền nước, phí dịch vụ, tổng tiền, đã thanh toán, ngày thanh toán |
| 6 | Sự cố | Hỏng hóc người thuê báo | Mã, phòng, người báo, mô tả, ngày báo, trạng thái |
| 7 | Bảng giá | Đơn giá áp dụng khi tính tiền | Giá điện, giá nước, phí dịch vụ |

### 1.6. Quy tắc nghiệp vụ

| Mã | Quy tắc |
|---|---|
| BR01 | Mỗi phòng có tối đa **một** hợp đồng còn hiệu lực; mỗi người thuê đứng tên tối đa một hợp đồng còn hiệu lực. |
| BR02 | Số người ở phải từ 1 đến sức chứa của phòng. |
| BR03 | Không cho thuê phòng đang bảo trì; không chuyển phòng đang có người thuê sang bảo trì. |
| BR04 | Chỉ số mới không được nhỏ hơn chỉ số cũ; chỉ số không âm. Chỉ số cũ của tháng này là chỉ số mới của tháng trước (tháng đầu tiên lấy chỉ số khi nhận phòng). |
| BR05 | Tiền điện = (điện mới − điện cũ) × giá điện; tiền nước = (nước mới − nước cũ) × giá nước. Mặc định giá điện 3.500 đ/kWh, giá nước 25.000 đ/m³, phí dịch vụ 100.000 đ/phòng/tháng. |
| BR06 | Ở trọn tháng thì trả đủ giá thuê. Vào ở hoặc trả phòng giữa tháng: tiền phòng = giá thuê × số ngày ở / số ngày của tháng, làm tròn đến nghìn đồng. Không ở ngày nào trong tháng thì không thu tiền phòng và phí dịch vụ. |
| BR07 | Mỗi hợp đồng chỉ có một hóa đơn cho mỗi tháng. Đã lập hóa đơn thì không được sửa chỉ số tháng đó. |
| BR08 | Hạn nộp tiền là ngày 10 của tháng kế tiếp. Quá hạn mà chưa nộp thì hóa đơn ở trạng thái **Quá hạn**. |
| BR09 | Đổi đơn giá hoặc giá thuê chỉ áp dụng cho hóa đơn, hợp đồng lập sau thời điểm đổi. |
| BR10 | CCCD gồm đúng 12 chữ số; số điện thoại gồm 10 chữ số, bắt đầu bằng 0; không trùng giữa các người thuê. |
| BR11 | Không xóa phòng đã từng có hợp đồng (để giữ lịch sử hóa đơn); chỉ chuyển sang bảo trì. |

---

## Chương 2. Phân tích và đặc tả yêu cầu phần mềm

### 2.1. Yêu cầu chức năng

| Mã | Chức năng | Tác nhân |
|---|---|---|
| F1 | Đăng nhập, đăng xuất theo vai trò | Chủ trọ, Người thuê |
| F2 | Quản lý phòng: thêm, sửa, xóa, đánh dấu bảo trì, xem sơ đồ trạng thái phòng | Chủ trọ |
| F3 | Quản lý người thuê: thêm, xem danh sách | Chủ trọ |
| F4 | Quản lý hợp đồng: lập hợp đồng, kết thúc hợp đồng (trả phòng) | Chủ trọ |
| F5 | Ghi chỉ số điện nước hằng tháng | Chủ trọ |
| F6 | Lập hóa đơn tháng cho tất cả phòng đang thuê | Chủ trọ |
| F7 | Xác nhận thanh toán hóa đơn | Chủ trọ |
| F8 | Xem hóa đơn và công nợ của phòng mình | Người thuê |
| F9 | Báo sự cố; theo dõi và cập nhật trạng thái sự cố | Người thuê, Chủ trọ |
| F10 | Xem tổng quan, báo cáo doanh thu theo tháng | Chủ trọ |
| F11 | Cấu hình đơn giá điện, nước, phí dịch vụ | Chủ trọ |

### 2.2. Yêu cầu phi chức năng

| Mã | Yêu cầu |
|---|---|
| NF1 | **Dễ dùng:** giao diện tiếng Việt, chạy trên trình duyệt máy tính và điện thoại; chủ trọ không cần kiến thức tin học vẫn dùng được. |
| NF2 | **Chính xác:** tiền tính bằng số nguyên (đồng), không dùng số thực để tránh sai số làm tròn. |
| NF3 | **An toàn:** mật khẩu chủ trọ lưu dạng băm có muối (PBKDF2-SHA256); người thuê chỉ xem được dữ liệu phòng của mình. |
| NF4 | **Toàn vẹn dữ liệu:** mọi ràng buộc BR01–BR11 được kiểm tra ở tầng điều khiển, ràng buộc khóa và duy nhất được đặt thêm ở CSDL. |
| NF5 | **Hiệu năng:** với quy mô khu trọ (dưới 100 phòng), mọi thao tác phản hồi dưới 1 giây. |
| NF6 | **Dễ cài đặt:** chỉ cần Python, không cần máy chủ CSDL riêng (dùng SQLite). |
| NF7 | **Dễ bảo trì:** tách tầng giao diện, điều khiển, thực thể; có bộ kiểm thử tự động. |

### 2.3. Các tác nhân của hệ thống

| Tác nhân | Tiến trình nghiệp vụ tham gia | Kết quả đem lại |
|---|---|---|
| Chủ trọ | Quản lý phòng, người thuê, hợp đồng; ghi điện nước; lập hóa đơn; thu tiền; xử lý sự cố; xem báo cáo; cấu hình giá | Tính tiền đúng, biết ngay phòng nào nợ, theo dõi doanh thu |
| Người thuê | Xem thông tin phòng, hóa đơn, công nợ; báo sự cố | Tự kiểm tra tiền phải nộp, sự cố được ghi nhận |

### 2.4. Các ca sử dụng

| Gói | Ca sử dụng |
|---|---|
| Hệ thống | UC01 Đăng nhập · UC02 Đăng xuất · UC15 Cấu hình đơn giá |
| Quản lý phòng | UC03 Thêm phòng · UC04 Sửa phòng (đánh dấu bảo trì) · UC05 Xóa phòng · UC06 Xem tổng quan |
| Quản lý thuê | UC07 Thêm người thuê · UC08 Lập hợp đồng · UC09 Kết thúc hợp đồng |
| Thu tiền | UC10 Ghi chỉ số điện nước · UC11 Lập hóa đơn tháng · UC12 Xác nhận thanh toán · UC13 Xem hóa đơn của tôi · UC14 Xem báo cáo doanh thu |
| Sự cố | UC16 Báo sự cố · UC17 Cập nhật trạng thái sự cố |

### 2.5. Biểu đồ ca sử dụng

```mermaid
flowchart LR
    CT["👤 Chủ trọ"]
    NT["👤 Người thuê"]
    subgraph HT["Hệ thống quản lý phòng trọ"]
        direction TB
        UC01(["UC01 Đăng nhập"])
        UC03(["UC03–05 Quản lý phòng"])
        UC06(["UC06 Xem tổng quan"])
        UC07(["UC07 Thêm người thuê"])
        UC08(["UC08 Lập hợp đồng"])
        UC09(["UC09 Kết thúc hợp đồng"])
        UC10(["UC10 Ghi chỉ số điện nước"])
        UC11(["UC11 Lập hóa đơn tháng"])
        UC12(["UC12 Xác nhận thanh toán"])
        UC13(["UC13 Xem hóa đơn của tôi"])
        UC14(["UC14 Xem báo cáo doanh thu"])
        UC15(["UC15 Cấu hình đơn giá"])
        UC16(["UC16 Báo sự cố"])
        UC17(["UC17 Cập nhật sự cố"])
    end
    CT --- UC01 & UC03 & UC06 & UC07 & UC08 & UC09 & UC10 & UC11 & UC12 & UC14 & UC15 & UC17
    NT --- UC01 & UC13 & UC16
    UC11 -.->|«include»| UC10
    UC08 -.->|«include»| UC07
```

> Ghi chú: UC11 *include* UC10 vì không thể lập hóa đơn khi chưa ghi chỉ số tháng đó. UC08 *include* UC07 vì hợp đồng cần có người thuê đã được ghi thông tin. Mọi ca sử dụng khác UC01 đều yêu cầu đã đăng nhập.

### 2.6. Mô tả các ca sử dụng

**UC01. Đăng nhập**

- *Tác nhân:* Chủ trọ, Người thuê.
- *Mô tả chung:* Người dùng xác thực để vào hệ thống với đúng vai trò. Chủ trọ dùng tên đăng nhập và mật khẩu. Người thuê dùng số điện thoại và 4 số cuối CCCD, và chỉ đăng nhập được khi còn hợp đồng hiệu lực.
- *Tiền điều kiện:* Chưa đăng nhập.
- *Luồng sự kiện chính:*

| Hành động của tác nhân | Phản ứng của hệ thống | Dữ liệu liên quan |
|---|---|---|
| 1. Mở ứng dụng | 2. Hiện màn hình đăng nhập với hai thẻ Chủ trọ / Người thuê | |
| 3. Chọn vai trò, nhập thông tin, nhấn Đăng nhập | 4. Kiểm tra thông tin | Bảng tai_khoan / nguoi_thue, hop_dong |
| | 5. Mở trang chính theo vai trò | |

- *Luồng sự kiện phụ:* 4a. Thông tin sai, hoặc người thuê không còn hợp đồng: hiện thông báo lỗi, quay lại bước 3.
- *Hậu điều kiện:* Phiên làm việc ghi nhận vai trò (và mã người thuê nếu là người thuê).

**UC08. Lập hợp đồng**

- *Tác nhân:* Chủ trọ.
- *Mô tả chung:* Ghi nhận việc cho một người thuê một phòng trống.
- *Tiền điều kiện:* Đã đăng nhập vai trò chủ trọ; có ít nhất một phòng trống và một người thuê chưa có hợp đồng.
- *Luồng sự kiện chính:*

| Hành động của tác nhân | Phản ứng của hệ thống | Dữ liệu liên quan |
|---|---|---|
| 1. Chọn chức năng Hợp đồng → Lập hợp đồng | 2. Hiện danh sách phòng trống và người thuê chưa có hợp đồng | Bảng phong, nguoi_thue, hop_dong |
| 3. Chọn phòng, người đại diện, ngày bắt đầu; nhập số người, tiền cọc, chỉ số điện nước đầu | | |
| 4. Nhấn Lập hợp đồng | 5. Kiểm tra BR01, BR02, BR03; lấy giá thuê hiện tại của phòng | Bảng phong, hop_dong |
| | 6. Lưu hợp đồng, phòng chuyển sang Đang thuê, hiện thông báo thành công | Bảng hop_dong |

- *Luồng sự kiện phụ:* 5a. Vi phạm quy tắc (phòng đã có hợp đồng, quá sức chứa, phòng bảo trì, người thuê đang đứng tên hợp đồng khác, số âm): hiện lý do, không lưu.
- *Hậu điều kiện:* Có một hợp đồng hiệu lực cho phòng; giá thuê được chốt trong hợp đồng.

**UC10. Ghi chỉ số điện nước**

- *Tác nhân:* Chủ trọ.
- *Mô tả chung:* Nhập chỉ số mới của các phòng đang thuê trong một tháng.
- *Tiền điều kiện:* Có hợp đồng hiệu lực.
- *Luồng sự kiện chính:*

| Hành động của tác nhân | Phản ứng của hệ thống | Dữ liệu liên quan |
|---|---|---|
| 1. Chọn chức năng Ghi điện nước, chọn tháng | 2. Liệt kê các phòng đang thuê, mỗi phòng hiện chỉ số cũ tự động (BR04) và đánh dấu đã ghi/chưa ghi | Bảng hop_dong, chi_so |
| 3. Nhập chỉ số điện mới, nước mới cho từng phòng; nhấn Lưu | 4. Với từng phòng: kiểm tra tháng đã lập hóa đơn chưa (BR07), kiểm tra chỉ số (BR04) | Bảng hoa_don, chi_so |
| | 5. Lưu (ghi đè nếu tháng đó đã ghi) và báo thành công | Bảng chi_so |

- *Luồng sự kiện phụ:* 4a. Phòng nào vi phạm thì báo lỗi riêng phòng đó; các phòng hợp lệ vẫn được lưu.
- *Hậu điều kiện:* Mỗi phòng có một bản ghi chỉ số cho tháng đã chọn.

**UC11. Lập hóa đơn tháng**

- *Tác nhân:* Chủ trọ.
- *Mô tả chung:* Tính tiền và tạo hóa đơn tháng cho mọi phòng đang thuê.
- *Tiền điều kiện:* Đã ghi chỉ số tháng đó (UC10).
- *Luồng sự kiện chính:*

| Hành động của tác nhân | Phản ứng của hệ thống | Dữ liệu liên quan |
|---|---|---|
| 1. Chọn chức năng Hóa đơn, chọn tháng, nhấn Lập hóa đơn | 2. Lấy danh sách hợp đồng hiệu lực và bảng giá hiện hành | Bảng hop_dong, cau_hinh |
| | 3. Với từng hợp đồng: kiểm tra chưa có hóa đơn tháng đó (BR07) và đã có chỉ số; tính tiền phòng (BR06), điện, nước (BR05), phí dịch vụ | Bảng hoa_don, chi_so |
| | 4. Lưu hóa đơn, hiện danh sách phòng đã lập và các phòng bị lỗi kèm lý do | Bảng hoa_don |

- *Luồng sự kiện phụ:* 3a. Phòng chưa ghi chỉ số hoặc đã có hóa đơn: bỏ qua phòng đó, báo lý do.
- *Hậu điều kiện:* Mỗi hợp đồng hiệu lực có một hóa đơn tháng ở trạng thái Chưa thanh toán; chỉ số tháng đó bị khóa.

**UC12. Xác nhận thanh toán**

- *Tác nhân:* Chủ trọ.
- *Tiền điều kiện:* Có hóa đơn chưa thanh toán.
- *Luồng sự kiện chính:*

| Hành động của tác nhân | Phản ứng của hệ thống | Dữ liệu liên quan |
|---|---|---|
| 1. Chọn hóa đơn chưa thanh toán, chọn ngày nhận tiền, nhấn Xác nhận | 2. Kiểm tra hóa đơn chưa được thanh toán trước đó | Bảng hoa_don |
| | 3. Ghi nhận đã thanh toán và ngày thanh toán | Bảng hoa_don |

- *Luồng sự kiện phụ:* 2a. Hóa đơn đã thanh toán: báo lỗi, không ghi đè.
- *Hậu điều kiện:* Hóa đơn ở trạng thái Đã thanh toán, công nợ giảm tương ứng.

**UC16. Báo sự cố**

- *Tác nhân:* Người thuê.
- *Luồng sự kiện chính:*

| Hành động của tác nhân | Phản ứng của hệ thống | Dữ liệu liên quan |
|---|---|---|
| 1. Chọn Báo sự cố, nhập mô tả, nhấn Gửi | 2. Kiểm tra mô tả có ít nhất 5 ký tự | |
| | 3. Lưu sự cố trạng thái Mới với phòng của người thuê và ngày hiện tại; hiện danh sách sự cố của phòng | Bảng su_co |

- *Hậu điều kiện:* Chủ trọ thấy sự cố mới ở trang Tổng quan và trang Sự cố.

Các ca sử dụng còn lại (UC02–UC07, UC09, UC13–UC15, UC17) là các thao tác thêm/sửa/xem đơn giản, có luồng tương tự UC08 và được liệt kê đầy đủ ở mục 2.8.

### 2.7. Mô hình khái niệm

```mermaid
classDiagram
    direction LR
    class Phong {
        maPhong
        tang
        dienTich
        giaThue
        sucChua
        baoTri
    }
    class NguoiThue {
        hoTen
        cccd
        sdt
        queQuan
    }
    class HopDong {
        ngayBatDau
        ngayKetThuc
        giaThue
        tienCoc
        soNguoi
        dienDau
        nuocDau
        hieuLuc
    }
    class ChiSo {
        thang
        dienCu
        dienMoi
        nuocCu
        nuocMoi
    }
    class HoaDon {
        thang
        tienPhong
        tienDien
        tienNuoc
        phiDichVu
        tongTien
        daThanhToan
    }
    class SuCo {
        moTa
        ngayBao
        trangThai
    }
    class BangGia {
        giaDien
        giaNuoc
        phiDichVu
    }
    Phong "1" -- "0..*" HopDong : được thuê theo
    NguoiThue "1" -- "0..*" HopDong : đứng tên
    Phong "1" -- "0..*" ChiSo : có
    HopDong "1" -- "0..*" HoaDon : phát sinh
    Phong "1" -- "0..*" SuCo : gặp
    NguoiThue "0..1" -- "0..*" SuCo : báo
    HoaDon ..> BangGia : tính theo
```

### 2.8. Các thao tác hệ thống

| **o1.** | Lập hợp đồng |
|---|---|
| Chức năng | Tạo hợp đồng thuê cho một phòng trống |
| Kiểu | Hiện |
| Ngoại lệ | Phòng không tồn tại / đang có hợp đồng / đang bảo trì; người thuê không tồn tại hoặc đang có hợp đồng khác; số người ngoài [1, sức chứa]; tiền cọc hoặc chỉ số âm |
| Đầu ra | Số hợp đồng mới |
| Tiền điều kiện | Phòng trống, người thuê chưa có hợp đồng hiệu lực |
| Hậu điều kiện | Hợp đồng hiệu lực được tạo, giá thuê được sao từ phòng |
| Tham chiếu | UC08 |

| **o2.** | Ghi chỉ số |
|---|---|
| Chức năng | Lưu chỉ số điện nước tháng của một phòng; chỉ số cũ tự lấy theo BR04 |
| Kiểu | Hiện |
| Ngoại lệ | Tháng sai định dạng; phòng không có hợp đồng; tháng trước ngày bắt đầu hợp đồng; tháng đã có hóa đơn; chỉ số âm hoặc nhỏ hơn chỉ số cũ |
| Đầu ra | Không |
| Tiền điều kiện | Phòng có hợp đồng hiệu lực |
| Hậu điều kiện | Có đúng một bản ghi chỉ số cho (phòng, tháng) |
| Tham chiếu | UC10 |

| **o3.** | Lập hóa đơn |
|---|---|
| Chức năng | Tính và lưu hóa đơn của một hợp đồng trong một tháng |
| Kiểu | Hiện |
| Ngoại lệ | Hợp đồng không tồn tại; đã có hóa đơn tháng đó; chưa ghi chỉ số |
| Đầu ra | Số hóa đơn mới |
| Tiền điều kiện | Đã ghi chỉ số tháng đó |
| Hậu điều kiện | Hóa đơn Chưa thanh toán được tạo; tổng tiền = tiền phòng + điện + nước + dịch vụ |
| Tham chiếu | UC11 |

| **o4.** | Xác nhận thanh toán |
|---|---|
| Chức năng | Đánh dấu hóa đơn đã thu tiền |
| Kiểu | Hiện |
| Ngoại lệ | Hóa đơn không tồn tại hoặc đã thanh toán |
| Đầu ra | Không |
| Tiền điều kiện | Hóa đơn chưa thanh toán |
| Hậu điều kiện | Hóa đơn đã thanh toán, có ngày thanh toán |
| Tham chiếu | UC12 |

| **o5.** | Kết thúc hợp đồng |
|---|---|
| Chức năng | Ghi ngày trả phòng, hợp đồng hết hiệu lực, phòng trở lại trống |
| Kiểu | Hiện |
| Ngoại lệ | Hợp đồng không tồn tại hoặc đã kết thúc; ngày kết thúc trước ngày bắt đầu |
| Tham chiếu | UC09 |

| **o6.** | Trạng thái hóa đơn |
|---|---|
| Chức năng | Tính trạng thái hiển thị của hóa đơn theo ngày hiện tại (BR08) |
| Kiểu | Ẩn (hệ thống tự gọi khi hiển thị danh sách hóa đơn) |
| Đầu ra | Đã thanh toán / Chưa thanh toán / Quá hạn |
| Tham chiếu | UC06, UC11, UC13 |

---

## Chương 3. Thiết kế phần mềm

### 3.1. Thiết kế kiến trúc

Hệ thống dùng **kiến trúc phân tầng** gồm ba tầng, ứng với ba loại lớp trong phân tích hướng đối tượng (giao diện — điều khiển — thực thể). Tầng trên chỉ gọi tầng ngay dưới nó.

```mermaid
flowchart TB
    U(["Trình duyệt<br/>Chủ trọ / Người thuê"])
    subgraph GD["Tầng giao diện (boundary) — gói giao_dien/"]
        A1["app.py<br/>đăng nhập, điều hướng"]
        A2["chu_tro.py<br/>9 trang của chủ trọ"]
        A3["nguoi_thue.py<br/>3 trang của người thuê"]
    end
    subgraph DK["Tầng điều khiển (control) — gói phongtro/"]
        B1["QuanLyPhongTro<br/>dich_vu.py"]
        B2["Quy tắc nghiệp vụ<br/>nghiep_vu.py"]
    end
    subgraph TT["Tầng thực thể (entity)"]
        C1["csdl.py<br/>lược đồ, kết nối"]
        C2[("SQLite<br/>data/phongtro.db")]
    end
    U <--> A1
    A1 --> A2 & A3
    A2 & A3 --> B1
    B1 --> B2
    B1 --> C1 --> C2
```

Lý do chọn kiến trúc này:

- **Ghép nối lỏng:** giao diện không viết câu lệnh SQL và không tự tính tiền; nó chỉ gọi phương thức của `QuanLyPhongTro`. Đổi Streamlit sang giao diện khác (web API, ứng dụng di động) không phải sửa tầng dưới.
- **Kết dính cao:** mọi quy tắc tính tiền và kiểm tra dữ liệu nằm trong một mô đun `nghiep_vu.py`, không phụ thuộc CSDL, nên kiểm thử đơn vị được trực tiếp.
- **Phù hợp quy mô:** một khu trọ chỉ cần một máy hoặc một dịch vụ web nhỏ; SQLite không cần cài máy chủ CSDL.

### 3.2. Thiết kế ca sử dụng

| Ca sử dụng | Lớp giao diện | Lớp điều khiển | Lớp thực thể |
|---|---|---|---|
| UC01 Đăng nhập | `man_hinh_dang_nhap` (app.py) | `QuanLyPhongTro.dang_nhap_chu_tro`, `dang_nhap_nguoi_thue` | TaiKhoan, NguoiThue, HopDong |
| UC03–05 Quản lý phòng | `trang_phong` | `them_phong`, `sua_phong`, `xoa_phong` | Phong, HopDong |
| UC06 Tổng quan | `trang_tong_quan` | `tong_quan`, `danh_sach_phong`, `danh_sach_hoa_don` | Phong, HoaDon, SuCo |
| UC07 Thêm người thuê | `trang_nguoi_thue` | `them_nguoi_thue` | NguoiThue |
| UC08 Lập hợp đồng | `trang_hop_dong` | `lap_hop_dong` | Phong, NguoiThue, HopDong |
| UC09 Kết thúc hợp đồng | `trang_hop_dong` | `ket_thuc_hop_dong` | HopDong |
| UC10 Ghi chỉ số | `trang_ghi_dien_nuoc` | `chi_so_cu`, `ghi_chi_so` | HopDong, ChiSo, HoaDon |
| UC11 Lập hóa đơn | `trang_hoa_don` | `lap_hoa_don_ca_thang`, `lap_hoa_don`, `tinh_hoa_don` | HopDong, ChiSo, HoaDon, BangGia |
| UC12 Xác nhận thanh toán | `trang_hoa_don` | `xac_nhan_thanh_toan` | HoaDon |
| UC13 Xem hóa đơn của tôi | `nguoi_thue.hien_thi` | `danh_sach_hoa_don`, `trang_thai_hoa_don` | HoaDon |
| UC14 Báo cáo | `trang_bao_cao` | `bao_cao_doanh_thu` | HoaDon |
| UC15 Cấu hình | `trang_cau_hinh` | `lay_cau_hinh`, `cap_nhat_cau_hinh` | BangGia |
| UC16–17 Sự cố | `nguoi_thue.hien_thi`, `trang_su_co` | `bao_su_co`, `cap_nhat_su_co` | SuCo |

**Biểu đồ tuần tự UC11 — Lập hóa đơn tháng**

```mermaid
sequenceDiagram
    actor CT as Chủ trọ
    participant GD as trang_hoa_don
    participant QL as QuanLyPhongTro
    participant NV as nghiep_vu
    participant DB as SQLite
    CT->>GD: Chọn tháng, nhấn "Lập hóa đơn"
    GD->>QL: lap_hoa_don_ca_thang(thang)
    QL->>DB: Lấy hợp đồng hiệu lực
    loop Mỗi hợp đồng
        QL->>DB: Đã có hóa đơn (hợp đồng, tháng)?
        alt Đã có
            QL-->>QL: Ghi lỗi "đã có hóa đơn"
        else Chưa có
            QL->>DB: Lấy chỉ số tháng, bảng giá
            alt Chưa ghi chỉ số
                QL-->>QL: Ghi lỗi "chưa ghi chỉ số"
            else Đã ghi
                QL->>NV: tinh_hoa_don(...)
                NV->>NV: tinh_tien_phong, tinh_tien_tieu_thu
                NV-->>QL: ChiTietHoaDon
                QL->>DB: INSERT hoa_don
            end
        end
    end
    QL-->>GD: (phòng thành công, danh sách lỗi)
    GD-->>CT: Hiện kết quả và bảng hóa đơn
```

**Biểu đồ tuần tự UC08 — Lập hợp đồng**

```mermaid
sequenceDiagram
    actor CT as Chủ trọ
    participant GD as trang_hop_dong
    participant QL as QuanLyPhongTro
    participant NV as nghiep_vu
    participant DB as SQLite
    CT->>GD: Chọn phòng, người thuê, nhập thông tin
    GD->>QL: lap_hop_dong(ma_phong, nguoi_thue_id, ...)
    QL->>DB: lay_phong, hop_dong_hieu_luc_cua_phong, ..._cua_nguoi_thue
    QL->>NV: kiem_tra_so_nguoi(so_nguoi, suc_chua)
    alt Vi phạm quy tắc
        NV-->>QL: LoiNghiepVu
        QL-->>GD: LoiNghiepVu(lý do)
        GD-->>CT: Hiện thông báo lỗi
    else Hợp lệ
        QL->>DB: INSERT hop_dong (giá thuê lấy từ phòng)
        QL-->>GD: số hợp đồng
        GD-->>CT: "Đã lập hợp đồng phòng ..."
    end
```

### 3.3. Biểu đồ lớp mức thiết kế

```mermaid
classDiagram
    direction TB
    class QuanLyPhongTro {
        -conn: Connection
        +dang_nhap_chu_tro(ten, mat_khau) bool
        +dang_nhap_nguoi_thue(sdt, bon_so_cuoi_cccd) dict
        +them_phong(ma, tang, dien_tich, gia, suc_chua)
        +sua_phong(ma, gia, suc_chua, bao_tri)
        +xoa_phong(ma)
        +danh_sach_phong() list
        +them_nguoi_thue(ho_ten, cccd, sdt, que_quan) int
        +lap_hop_dong(ma_phong, nguoi_thue_id, ngay, so_nguoi, coc, dien, nuoc) int
        +ket_thuc_hop_dong(id, ngay)
        +chi_so_cu(ma_phong, thang) tuple
        +ghi_chi_so(ma_phong, thang, dien_moi, nuoc_moi)
        +lap_hoa_don(hop_dong_id, thang) int
        +lap_hoa_don_ca_thang(thang) tuple
        +xac_nhan_thanh_toan(hoa_don_id, ngay)
        +bao_su_co(ma_phong, nguoi_thue_id, mo_ta) int
        +cap_nhat_su_co(id, trang_thai)
        +bao_cao_doanh_thu() list
        +tong_quan() dict
        +lay_cau_hinh() dict
        +cap_nhat_cau_hinh(dien, nuoc, dich_vu)
    }
    class nghiep_vu {
        <<module>>
        +kiem_tra_thang(thang)
        +kiem_tra_cccd(cccd)
        +kiem_tra_sdt(sdt)
        +kiem_tra_so_nguoi(so_nguoi, suc_chua)
        +kiem_tra_chi_so(cu, moi)
        +tinh_tien_tieu_thu(cu, moi, don_gia) int
        +tinh_tien_phong(gia, thang, bat_dau, ket_thuc) int
        +tinh_hoa_don(...) ChiTietHoaDon
        +han_thanh_toan(thang) date
        +trang_thai_hoa_don(da_tra, thang, hom_nay) str
    }
    class ChiTietHoaDon {
        <<dataclass>>
        +tien_phong: int
        +so_dien: int
        +tien_dien: int
        +so_nuoc: int
        +tien_nuoc: int
        +phi_dich_vu: int
        +tong() int
    }
    class LoiNghiepVu {
        <<exception>>
    }
    class csdl {
        <<module>>
        +LUOC_DO: str
        +ket_noi(duong_dan) Connection
    }
    class chu_tro {
        <<boundary>>
        +hien_thi(ql)
        trang_tong_quan / trang_phong / trang_nguoi_thue
        trang_hop_dong / trang_ghi_dien_nuoc / trang_hoa_don
        trang_su_co / trang_bao_cao / trang_cau_hinh
    }
    class nguoi_thue {
        <<boundary>>
        +hien_thi(ql, nguoi_thue_id)
    }
    chu_tro ..> QuanLyPhongTro : gọi
    nguoi_thue ..> QuanLyPhongTro : gọi
    QuanLyPhongTro ..> nghiep_vu : dùng
    QuanLyPhongTro ..> csdl : kết nối
    nghiep_vu ..> ChiTietHoaDon : tạo
    nghiep_vu ..> LoiNghiepVu : ném
    LoiNghiepVu --|> ValueError
```

### 3.4. Đặc tả một số phương thức

| ***Phương thức:*** | `tinh_tien_phong(gia_thue, thang, ngay_bat_dau, ngay_ket_thuc=None)` |
|---|---|
| *Chức năng* | Tính tiền phòng của một tháng theo số ngày ở thực tế (BR06) |
| *Phạm vi truy xuất* | public |
| *Danh sách đối* | `gia_thue: int` (đồng), `thang: str` (YYYY-MM), `ngay_bat_dau: date`, `ngay_ket_thuc: date \| None` |
| *Kiểu trả về* | `int` (đồng) |
| *Đặc tả thân* | tu_ngay = max(đầu tháng, ngày bắt đầu); den_ngay = min(cuối tháng, ngày kết thúc) hoặc cuối tháng nếu chưa kết thúc. Nếu den_ngay < tu_ngay trả 0; nếu số ngày ở bằng số ngày của tháng trả giá thuê; ngược lại trả làm_tròn_nghìn(giá × số ngày ở / số ngày tháng) |
| *Tiền điều kiện* | Không |
| *Hậu điều kiện* | 0 ≤ kết quả ≤ gia_thue |
| *Ngoại lệ* | `LoiNghiepVu` nếu giá âm, tháng sai định dạng, hoặc ngày kết thúc trước ngày bắt đầu |

| ***Phương thức:*** | `QuanLyPhongTro.ghi_chi_so(ma_phong, thang, dien_moi, nuoc_moi)` |
|---|---|
| *Chức năng* | Lưu chỉ số điện nước tháng của một phòng |
| *Phạm vi truy xuất* | public |
| *Kiểu trả về* | không |
| *Đặc tả thân* | Kiểm tra tháng; lấy hợp đồng hiệu lực; từ chối nếu tháng trước ngày bắt đầu hoặc đã có hóa đơn; lấy chỉ số cũ bằng `chi_so_cu`; kiểm tra chỉ số; `INSERT ... ON CONFLICT DO UPDATE` vào bảng chi_so trong một giao dịch |
| *Tiền điều kiện* | Phòng có hợp đồng hiệu lực |
| *Hậu điều kiện* | Tồn tại đúng một bản ghi chi_so(ma_phong, thang) |
| *Ngoại lệ* | `LoiNghiepVu` (xem thao tác o2) |

| ***Phương thức:*** | `QuanLyPhongTro.lap_hoa_don(hop_dong_id, thang)` |
|---|---|
| *Chức năng* | Tạo hóa đơn tháng cho một hợp đồng |
| *Phạm vi truy xuất* | public |
| *Kiểu trả về* | `int` — số hóa đơn |
| *Đặc tả thân* | Kiểm tra tháng; lấy hợp đồng; từ chối nếu đã có hóa đơn hoặc chưa có chỉ số; lấy bảng giá; gọi `tinh_hoa_don`; `INSERT` hóa đơn |
| *Tiền điều kiện* | Đã ghi chỉ số tháng |
| *Hậu điều kiện* | Có hóa đơn Chưa thanh toán; tong_tien = tien_phong + tien_dien + tien_nuoc + phi_dich_vu |
| *Ngoại lệ* | `LoiNghiepVu` (xem thao tác o3) |

### 3.5. Biểu đồ trạng thái

**Biểu đồ trạng thái của Phòng**

```mermaid
stateDiagram-v2
    [*] --> Trong : Thêm phòng
    Trong --> DangThue : Lập hợp đồng
    DangThue --> Trong : Kết thúc hợp đồng
    Trong --> BaoTri : Đánh dấu bảo trì
    BaoTri --> Trong : Bỏ đánh dấu bảo trì
    Trong --> [*] : Xóa (chỉ khi chưa từng có hợp đồng)
    Trong : Trống
    DangThue : Đang thuê
    BaoTri : Bảo trì
```

**Biểu đồ trạng thái của Hóa đơn**

```mermaid
stateDiagram-v2
    [*] --> ChuaTT : Lập hóa đơn
    ChuaTT --> DaTT : Xác nhận thanh toán
    ChuaTT --> QuaHan : Qua ngày 10 tháng sau
    QuaHan --> DaTT : Xác nhận thanh toán
    DaTT --> [*]
    ChuaTT : Chưa thanh toán
    QuaHan : Quá hạn
    DaTT : Đã thanh toán
```

### 3.6. Thiết kế cơ sở dữ liệu

```mermaid
erDiagram
    phong ||--o{ hop_dong : "được thuê"
    nguoi_thue ||--o{ hop_dong : "đứng tên"
    phong ||--o{ chi_so : "có"
    hop_dong ||--o{ hoa_don : "phát sinh"
    phong ||--o{ su_co : "gặp"
    nguoi_thue |o--o{ su_co : "báo"
    phong {
        TEXT ma_phong PK
        INTEGER tang
        REAL dien_tich
        INTEGER gia_thue
        INTEGER suc_chua
        INTEGER bao_tri
        TEXT ghi_chu
    }
    nguoi_thue {
        INTEGER id PK
        TEXT ho_ten
        TEXT cccd UK
        TEXT sdt UK
        TEXT que_quan
    }
    hop_dong {
        INTEGER id PK
        TEXT ma_phong FK
        INTEGER nguoi_thue_id FK
        TEXT ngay_bat_dau
        TEXT ngay_ket_thuc
        INTEGER gia_thue
        INTEGER tien_coc
        INTEGER so_nguoi
        INTEGER dien_dau
        INTEGER nuoc_dau
        INTEGER hieu_luc
    }
    chi_so {
        INTEGER id PK
        TEXT ma_phong FK
        TEXT thang
        INTEGER dien_cu
        INTEGER dien_moi
        INTEGER nuoc_cu
        INTEGER nuoc_moi
    }
    hoa_don {
        INTEGER id PK
        INTEGER hop_dong_id FK
        TEXT thang
        INTEGER tien_phong
        INTEGER so_dien
        INTEGER tien_dien
        INTEGER so_nuoc
        INTEGER tien_nuoc
        INTEGER phi_dich_vu
        INTEGER tong_tien
        INTEGER da_thanh_toan
        TEXT ngay_thanh_toan
    }
    su_co {
        INTEGER id PK
        TEXT ma_phong FK
        INTEGER nguoi_thue_id FK
        TEXT mo_ta
        TEXT ngay_bao
        TEXT trang_thai
    }
```

Ngoài ra có bảng `tai_khoan(ten_dang_nhap PK, mat_khau_bam, muoi)` và `cau_hinh(khoa PK, gia_tri)`.

Các ràng buộc đặt ở CSDL: `UNIQUE(ma_phong, thang)` trên chi_so và `UNIQUE(hop_dong_id, thang)` trên hoa_don (BR07); `UNIQUE` trên cccd, sdt (BR10); `CHECK` giá thuê, diện tích, sức chứa dương; khóa ngoại bật bằng `PRAGMA foreign_keys = ON`.

Thiết kế lưu **giá thuê trong hợp đồng** và **từng khoản tiền trong hóa đơn** (không tính lại khi xem) để khi chủ trọ đổi giá phòng hoặc bảng giá thì hóa đơn cũ không bị thay đổi (BR09).

### 3.7. Thiết kế giao diện

Giao diện theo các nguyên tắc ở mục 3.7 bài giảng: nhất quán (mọi trang có tiêu đề, bảng dữ liệu, rồi biểu mẫu thao tác), phản hồi rõ (mỗi thao tác báo thành công hoặc nêu lý do lỗi bằng tiếng Việt), hạn chế lỗi người dùng (chỉ cho chọn phòng trống khi lập hợp đồng, tự điền chỉ số cũ, ô số không cho nhập âm).

| Màn hình | Vai trò | Nội dung chính |
|---|---|---|
| Đăng nhập | Tất cả | Hai thẻ Chủ trọ / Người thuê, gợi ý tài khoản dùng thử |
| Tổng quan | Chủ trọ | 4 chỉ số (phòng đang thuê, phòng trống, công nợ, hóa đơn quá hạn), sơ đồ phòng theo màu, danh sách quá hạn |
| Phòng | Chủ trọ | Bảng phòng; thẻ Thêm / Sửa / Xóa |
| Người thuê | Chủ trọ | Bảng người thuê; biểu mẫu thêm |
| Hợp đồng | Chủ trọ | Bảng hợp đồng; thẻ Lập hợp đồng / Kết thúc hợp đồng |
| Ghi điện nước | Chủ trọ | Chọn tháng; mỗi phòng một dòng với chỉ số cũ tự điền |
| Hóa đơn | Chủ trọ | Chọn tháng; nút lập hóa đơn cả tháng; bảng chi tiết; xác nhận thanh toán |
| Sự cố | Chủ trọ | Bảng sự cố; cập nhật trạng thái |
| Báo cáo | Chủ trọ | Biểu đồ cột đã thu / còn nợ theo tháng; bảng số liệu |
| Cấu hình | Chủ trọ | Giá điện, giá nước, phí dịch vụ |
| Phòng của tôi / Hóa đơn / Báo sự cố | Người thuê | Thông tin hợp đồng, bảng hóa đơn và tổng nợ, gửi sự cố |

> *(Chèn ảnh chụp màn hình các trang khi chạy ứng dụng vào đây.)*

---

## Chương 4. Lập trình

### 4.1. Ngôn ngữ và công cụ

| Thành phần | Lựa chọn | Lý do |
|---|---|---|
| Ngôn ngữ | Python 3.10+ | Cú pháp rõ ràng, dễ đọc; thư viện chuẩn có sẵn SQLite, `hashlib`, `decimal` |
| Giao diện | Streamlit | Viết giao diện web bằng Python, không cần HTML/JS riêng; triển khai miễn phí lên Streamlit Cloud |
| CSDL | SQLite | Không cần cài máy chủ, một tệp duy nhất, đủ cho quy mô khu trọ |
| Xử lý bảng | pandas | Hiển thị bảng, biểu đồ báo cáo |
| Kiểm thử | pytest, Streamlit AppTest | Kiểm thử tự động ở mức đơn vị, tích hợp và hệ thống |
| Quản lý mã | Git | Theo dõi lịch sử thay đổi |

### 4.2. Cấu trúc mã nguồn

```
KyNghePhanMem_CNTT4/
├── app.py                 Điểm vào: đăng nhập, điều hướng theo vai trò
├── giao_dien/             Tầng giao diện
│   ├── __init__.py        Hàm hiển thị bảng dùng chung
│   ├── chu_tro.py         9 trang của chủ trọ
│   └── nguoi_thue.py      3 trang của người thuê
├── phongtro/              Tầng điều khiển và thực thể
│   ├── nghiep_vu.py       Quy tắc nghiệp vụ BR01–BR11 (không phụ thuộc CSDL)
│   ├── dich_vu.py         Lớp QuanLyPhongTro: thực hiện các ca sử dụng
│   ├── csdl.py            Lược đồ CSDL, kết nối SQLite
│   └── du_lieu_mau.py     Dữ liệu mẫu để chạy thử
├── tests/                 55 ca kiểm thử tự động
├── docs/BaoCao.md         Báo cáo này
└── requirements.txt       Thư viện cần cài
```

### 4.3. Phong cách lập trình

Theo mục 4.2 bài giảng, chương trình cần **dễ hiểu** vì phần lớn chi phí phần mềm nằm ở bảo trì. Bài làm áp dụng:

- **Đặt tên có nghĩa, thống nhất:** tên biến, hàm theo tiếng Việt không dấu, khớp với thuật ngữ nghiệp vụ (`tinh_tien_phong`, `ghi_chi_so`, `hop_dong_hieu_luc_cua_phong`), nên người đọc báo cáo tìm được ngay mã tương ứng. Hằng số viết hoa (`DON_GIA_DIEN_MAC_DINH`, `NGAY_HAN_THANH_TOAN`), không dùng "số ma thuật" trong mã.
- **Chú thích:** mỗi mô đun có docstring nêu vai trò; hàm phức tạp có docstring mô tả quy tắc; các nút quyết định của `tinh_tien_phong` được đánh dấu D1–D5 để đối chiếu với đồ thị kiểm thử.
- **Hàm ngắn, một nhiệm vụ:** mỗi phương thức của `QuanLyPhongTro` ứng với một thao tác hệ thống (mục 2.8).
- **Giao diện mô đun rõ ràng:** khai báo kiểu (type hints) cho đối và kết quả; dùng đối từ khóa bắt buộc (`*`) cho `tinh_hoa_don` vì hàm có nhiều đối cùng kiểu số, tránh truyền nhầm thứ tự.
- **Thông báo lỗi:** mọi lỗi nghiệp vụ là `LoiNghiepVu` với nội dung tiếng Việt nêu rõ nguyên nhân (ví dụ *"Chỉ số điện mới (1290) nhỏ hơn chỉ số cũ (1295)."*), giao diện hiển thị trực tiếp cho người dùng.

### 4.4. Lập trình tránh lỗi

Theo mục 4.3 bài giảng:

- **Tránh số thực:** bài giảng nêu "các phép toán được làm tròn, kết quả không chính xác tuyệt đối". Vì vậy mọi số tiền là số nguyên (đồng); phép chia tiền phòng theo ngày dùng `Decimal` và làm tròn nửa lên (`ROUND_HALF_UP`) đến hàng nghìn.
- **Đóng gói, che giấu thông tin:** giao diện không truy cập trực tiếp CSDL; kết nối `conn` chỉ được dùng bên trong `QuanLyPhongTro`.
- **Ném ngoại lệ thay vì trả mã lỗi:** mọi vi phạm quy tắc ném `LoiNghiepVu`; giao diện bắt ngoại lệ này qua một hàm chung `_thuc_hien`, nên lỗi dữ liệu không làm sập ứng dụng.
- **Kiểm tra dữ liệu hai lớp:** quy tắc được kiểm tra ở tầng điều khiển, đồng thời ràng buộc `UNIQUE`, `CHECK`, khóa ngoại ở CSDL chặn dữ liệu sai nếu có lỗi lập trình bỏ sót.
- **Giao dịch:** mỗi thao tác ghi dùng `with self.conn:` để hoặc ghi trọn, hoặc không ghi gì.
- **Chống tấn công SQL injection:** mọi câu lệnh SQL dùng tham số `?`, không ghép chuỗi dữ liệu người dùng.
- **Bảo mật mật khẩu:** băm PBKDF2-SHA256 200.000 vòng với muối ngẫu nhiên; so sánh bằng `hmac.compare_digest` để tránh tấn công đo thời gian.

### 4.5. Lập trình hướng hiệu quả

- Danh sách phòng kèm trạng thái và người đại diện lấy bằng **một** câu truy vấn `LEFT JOIN`, không truy vấn lặp theo từng phòng.
- Báo cáo doanh thu tổng hợp bằng `GROUP BY` trong CSDL thay vì cộng trong Python.
- Đối tượng `QuanLyPhongTro` được tạo một lần và dùng lại giữa các lần tải trang (`st.cache_resource`).

### 4.6. Cài đặt và chạy

```bash
cd KyNghePhanMem_CNTT4
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py               # mở http://localhost:8501
python -m pytest                   # chạy 55 ca kiểm thử
```

Bản chạy trực tuyến: https://kynghephanmem-cntt4-n1.streamlit.app/ (dữ liệu trở về dữ liệu mẫu mỗi khi ứng dụng khởi động lại).

Khi chạy trên máy, lần đầu hệ thống tự tạo `data/phongtro.db` với dữ liệu mẫu: 6 phòng, 4 người thuê, hóa đơn hai tháng gần nhất. Tài khoản chủ trọ: `chutro` / `chutro123`. Người thuê dùng thử: SĐT `0912000001`, 4 số cuối CCCD `1234`.

---

## Chương 5. Kiểm thử phần mềm

### 5.1. Kế hoạch kiểm thử

| Mức kiểm thử | Đối tượng | Kỹ thuật | Tệp | Số ca |
|---|---|---|---|---|
| Kiểm thử đơn vị | Các hàm trong `nghiep_vu.py` | Hộp đen: phân lớp tương đương, giá trị biên. Hộp trắng: đường cơ bản | `tests/test_nghiep_vu.py` | 41 |
| Kiểm thử tích hợp | `QuanLyPhongTro` + SQLite | Theo kịch bản ca sử dụng | `tests/test_dich_vu.py` | 11 |
| Kiểm thử hệ thống | Toàn bộ ứng dụng qua giao diện | Mô phỏng người dùng (Streamlit AppTest) | `tests/test_giao_dien.py` | 3 |

Mọi ca kiểm thử được tự động hóa bằng pytest, nên sau mỗi lần sửa mã chỉ cần chạy `python -m pytest` để kiểm thử hồi quy. Kiểm thử độ chấp nhận được thực hiện thủ công: chủ trọ dùng thử với dữ liệu mẫu theo kịch bản ở mục 5.5.

### 5.2. Kiểm thử hộp đen

**a) Tính tiền điện** (đặc tả BR04, BR05): đầu vào là chỉ số cũ, chỉ số mới, giá 3.500 đ/kWh.

Các lớp tương đương: (1) mới > cũ ≥ 0: hợp lệ; (2) mới = cũ: hợp lệ, tiền 0; (3) mới < cũ: không hợp lệ; (4) có chỉ số âm: không hợp lệ. Biên giữa lớp (2) và (3) nằm ở mới = cũ, nên chọn các giá trị cũ − 1, cũ, cũ + 1.

| Mã | Lớp / biên | Cũ | Mới | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|---|
| TC01 | Lớp hợp lệ | 1200 | 1295 | 332.500 đ | Đạt |
| TC02 | Biên: mới = cũ | 1200 | 1200 | 0 đ | Đạt |
| TC03 | Biên: mới = cũ + 1 | 1200 | 1201 | 3.500 đ | Đạt |
| TC04 | Biên: công tơ mới lắp | 0 | 0 | 0 đ | Đạt |
| TC05 | Biên: mới = cũ − 1 | 1200 | 1199 | Lỗi "nhỏ hơn chỉ số cũ" | Đạt |
| TC06 | Lớp âm | −1 | 10 | Lỗi "không được âm" | Đạt |
| TC07 | Lớp âm | 10 | −5 | Lỗi "không được âm" | Đạt |

**b) Số người ở** (BR02), phòng có sức chứa 3: lớp hợp lệ [1, 3], hai lớp không hợp lệ < 1 và > 3.

| Mã | Giá trị | Mong đợi | Kết quả |
|---|---|---|---|
| TC08 | 1 (biên dưới) | Hợp lệ | Đạt |
| TC09 | 3 (biên trên) | Hợp lệ | Đạt |
| TC10 | 0 (dưới biên) | Lỗi | Đạt |
| TC11 | 4 (trên biên) | Lỗi | Đạt |

**c) CCCD và số điện thoại** (BR10)

| Mã | Dữ liệu | Mong đợi | Kết quả |
|---|---|---|---|
| TC12 | CCCD `001203001234` (12 số) | Hợp lệ | Đạt |
| TC13 | CCCD 11 số | Lỗi | Đạt |
| TC14 | CCCD 13 số | Lỗi | Đạt |
| TC15 | CCCD có chữ cái | Lỗi | Đạt |
| TC16 | SĐT `0912345678` | Hợp lệ | Đạt |
| TC17 | SĐT `0912 345 678` có khoảng trắng | Hợp lệ, được chuẩn hóa | Đạt |
| TC18 | SĐT thiếu số 0 đầu | Lỗi | Đạt |
| TC19 | SĐT 11 số | Lỗi | Đạt |
| TC20 | Tháng `2026-13`, `2026-00`, `26-11`, `2026/11`, rỗng | Lỗi | Đạt |

**d) Trạng thái hóa đơn** (BR08) — dùng **bảng quyết định**:

| Điều kiện / Hành động | Luật 1 | Luật 2 | Luật 3 |
|---|---|---|---|
| Đã thanh toán? | Đúng | Sai | Sai |
| Hôm nay > ngày 10 tháng sau? | – | Sai | Đúng |
| **Trạng thái** | Đã thanh toán | Chưa thanh toán | Quá hạn |

| Mã | Luật | Dữ liệu | Mong đợi | Kết quả |
|---|---|---|---|---|
| TC21 | 1 | Đã trả, tháng 10/2026, ngày 01/12/2026 | Đã thanh toán | Đạt |
| TC22 | 2 (biên) | Chưa trả, tháng 11/2026, ngày 10/12/2026 | Chưa thanh toán | Đạt |
| TC23 | 3 (biên) | Chưa trả, tháng 11/2026, ngày 11/12/2026 | Quá hạn | Đạt |
| TC24 | 3 (qua năm) | Chưa trả, tháng 12/2026, ngày 11/01/2027 | Quá hạn | Đạt |

### 5.3. Kiểm thử hộp trắng — hàm `tinh_tien_phong`

**Bước 1. Đồ thị dòng điều khiển.** Hàm có 5 nút quyết định nhị phân:

```mermaid
flowchart TD
    S([Bắt đầu]) --> D1{"D1: gia_thue < 0?"}
    D1 -- Đúng --> E1[/"Lỗi: giá âm"/]
    D1 -- Sai --> A["Tính đầu tháng, cuối tháng"]
    A --> D2{"D2: ngay_ket_thuc is None?"}
    D2 -- Đúng --> B1["den_ngay = cuối tháng"]
    D2 -- Sai --> D3{"D3: ket_thuc < bat_dau?"}
    D3 -- Đúng --> E2[/"Lỗi: kết thúc trước bắt đầu"/]
    D3 -- Sai --> B2["den_ngay = min(cuối tháng, kết thúc)"]
    B1 --> C["tu_ngay = max(đầu tháng, bắt đầu)"]
    B2 --> C
    C --> D4{"D4: den_ngay < tu_ngay?"}
    D4 -- Đúng --> R0[/"Trả về 0"/]
    D4 -- Sai --> N["so_ngay_o = den − tu + 1"]
    N --> D5{"D5: so_ngay_o = số ngày tháng?"}
    D5 -- Đúng --> R1[/"Trả về gia_thue"/]
    D5 -- Sai --> R2[/"Trả về làm tròn(giá × ngày ở / ngày tháng)"/]
```

**Bước 2. Độ phức tạp Cyclomatic:** đồ thị có P = 5 nút quyết định nhị phân, nên C = P + 1 = **6**. Cần tối thiểu 6 đường cơ bản.

**Bước 3. Các đường cơ bản và ca kiểm thử** (giá thuê 3.000.000 đ, tháng 11/2026 có 30 ngày):

| Mã | Đường đi | Dữ liệu vào | Mong đợi | Kết quả |
|---|---|---|---|---|
| TC25 | D1 Đúng | giá = −1 | Lỗi "Giá thuê không được âm" | Đạt |
| TC26 | D1 S → D2 Đ → D4 Đ | bắt đầu 01/12/2026, chưa kết thúc | 0 đ | Đạt |
| TC27 | D1 S → D2 Đ → D4 S → D5 Đ | bắt đầu 01/01/2026, chưa kết thúc | 3.000.000 đ | Đạt |
| TC28 | D1 S → D2 Đ → D4 S → D5 S | bắt đầu 15/11/2026 (16 ngày) | 1.600.000 đ | Đạt |
| TC29 | D1 S → D2 S → D3 Đ | bắt đầu 10/11, kết thúc 05/11 | Lỗi "Ngày kết thúc…" | Đạt |
| TC30 | D1 S → D2 S → D3 S → D4 S → D5 S | 01/01/2026 → 10/11/2026 (10 ngày) | 1.000.000 đ | Đạt |

Ca bổ sung để phủ hết các nhánh khi D2 sai:

| Mã | Đường đi | Dữ liệu vào | Mong đợi | Kết quả |
|---|---|---|---|---|
| TC31 | D2 S → D3 S → D4 Đ | 01/09/2026 → 20/10/2026 (đã trả phòng từ tháng 10) | 0 đ | Đạt |
| TC32 | D2 S → D3 S → D4 S → D5 Đ | 01/09/2026 → 30/11/2026 | 3.000.000 đ | Đạt |
| TC33 | Biên làm tròn, tháng 2 năm nhuận | giá 2.500.000, tháng 02/2028, vào 20/02 (10/29 ngày) | 862.068,96 → 862.000 đ | Đạt |
| TC34 | `tinh_hoa_don` tổng hợp | P101 tháng 11: điện 1295→1402, nước 348→357 | 2.500.000 + 374.500 + 225.000 + 100.000 = 3.199.500 đ | Đạt |
| TC35 | `tinh_hoa_don` khi không ở ngày nào | bắt đầu 01/12, tháng 11 | 0 đ (không thu phí dịch vụ) | Đạt |

### 5.4. Kiểm thử tích hợp

| Mã | Kịch bản | Mong đợi | Kết quả |
|---|---|---|---|
| IT01 | Đăng nhập chủ trọ đúng / sai mật khẩu / sai tài khoản | Chỉ trường hợp đúng thành công | Đạt |
| IT02 | Người thuê đăng nhập đúng, sai 4 số CCCD, để trống; sau khi kết thúc hợp đồng | Chỉ thành công khi đúng và còn hợp đồng | Đạt |
| IT03 | Thêm phòng trùng mã (khác chữ hoa/thường), thêm người thuê trùng CCCD | Bị từ chối | Đạt |
| IT04 | Lập hợp đồng thứ hai cho phòng đang thuê | Bị từ chối (BR01), trạng thái phòng đúng | Đạt |
| IT05 | Lập hợp đồng vượt sức chứa; cho phòng bảo trì | Bị từ chối (BR02, BR03) | Đạt |
| IT06 | Chỉ số cũ tháng đầu lấy từ hợp đồng, tháng sau lấy từ tháng trước; nhập chỉ số nhỏ hơn | Đúng BR04 | Đạt |
| IT07 | Lập hóa đơn khi chưa ghi chỉ số → ghi chỉ số → lập → lập lại → sửa chỉ số → thanh toán 2 lần | Đúng tổng tiền; chặn lập trùng, sửa chỉ số, thanh toán trùng | Đạt |
| IT08 | Đổi đơn giá giữa hai tháng | Hóa đơn cũ giữ giá cũ, hóa đơn mới dùng giá mới (BR09) | Đạt |
| IT09 | Xóa phòng đã có hợp đồng và phòng chưa có | Chỉ xóa được phòng chưa có (BR11) | Đạt |
| IT10 | Báo sự cố mô tả quá ngắn; cập nhật trạng thái hợp lệ / không hợp lệ | Đúng ràng buộc | Đạt |
| IT11 | Nạp dữ liệu mẫu 2 lần, kiểm tra tổng quan | Chỉ nạp 1 lần; 4 phòng thuê, 1 trống, 1 bảo trì, 1 hóa đơn quá hạn | Đạt |

### 5.5. Kiểm thử hệ thống

| Mã | Kịch bản (thao tác trên giao diện) | Mong đợi | Kết quả |
|---|---|---|---|
| ST01 | Đăng nhập chủ trọ với mật khẩu sai | Hiện "Sai tên đăng nhập hoặc mật khẩu" | Đạt |
| ST02 | Đăng nhập chủ trọ, lần lượt mở cả 9 trang | Không trang nào lỗi, mỗi trang có tiêu đề | Đạt |
| ST03 | Người thuê đăng nhập, mở trang Hóa đơn | Hiện "Hóa đơn của tôi" | Đạt |

Kịch bản kiểm thử chấp nhận (thủ công): chủ trọ thêm phòng P401 → thêm người thuê → lập hợp đồng ngày 15 → ghi chỉ số → lập hóa đơn → kiểm tra tiền phòng tính theo ngày → người thuê đăng nhập xem hóa đơn, báo sự cố → chủ trọ xác nhận thanh toán, cập nhật sự cố → xem báo cáo.

### 5.6. Kết quả kiểm thử

```
$ python -m pytest
.......................................................                  [100%]
55 passed
```

Toàn bộ **55/55** ca kiểm thử đạt. Khi dựng đồ thị dòng điều khiển, phiên bản đầu của `tinh_tien_phong` dùng điều kiện ghép (`ngay_ket_thuc is not None and ...`) và biểu thức điều kiện viết trên một dòng nên khó xác định các đường đi. Hàm đã được viết lại thành 5 quyết định tách bạch như hình ở mục 5.3, sau đó chạy lại toàn bộ kiểm thử để chắc chắn kết quả tính tiền không đổi.

---

## Chương 6. Bảo trì phần mềm

### 6.1. Các loại bảo trì áp dụng cho hệ thống

| Loại bảo trì | Ví dụ cụ thể với hệ thống | Cách thiết kế hiện tại hỗ trợ |
|---|---|---|
| **Bảo trì hiệu chỉnh** (sửa lỗi) | Người thuê phản ánh hóa đơn tháng 2 năm nhuận bị tính sai | Lỗi khoanh vùng được trong `tinh_tien_phong`; thêm ca kiểm thử tái hiện lỗi rồi sửa; chạy lại 55 ca để chắc không phát sinh lỗi mới |
| **Bảo trì tiếp hợp** (thích ứng môi trường) | Nhà nước đổi giá điện bậc thang; chuyển từ SQLite sang PostgreSQL khi quản lý nhiều khu trọ; Streamlit ra phiên bản mới đổi API (đã gặp: tham số `use_container_width` được thay bằng `width`) | Giá điện nằm trong bảng cấu hình; mọi truy cập CSDL tập trung ở `QuanLyPhongTro` và `csdl.py` |
| **Bảo trì hoàn thiện** (thêm/đổi chức năng theo yêu cầu người dùng) | Gửi hóa đơn qua Zalo/email; tạo mã QR chuyển khoản VietQR theo số tiền; tính tiền nước theo đầu người thay vì theo khối | Thêm phương thức mới ở tầng điều khiển, không sửa các phương thức cũ; giao diện chỉ thêm nút |
| **Bảo trì phòng ngừa** (cải thiện để dễ bảo trì về sau) | Thêm nhật ký thao tác (ai sửa gì, lúc nào); sao lưu tự động tệp CSDL; tách `dich_vu.py` thành nhiều lớp khi số chức năng tăng | Kiến trúc phân tầng, bộ kiểm thử tự động làm lưới an toàn khi tái cấu trúc |

### 6.2. Quy trình xử lý một yêu cầu bảo trì

```mermaid
flowchart TD
    A([Yêu cầu bảo trì]) --> B[Phân loại: hiệu chỉnh / tiếp hợp / hoàn thiện / phòng ngừa]
    B --> C[Đánh giá ảnh hưởng: tầng nào, quy tắc BR nào, ca kiểm thử nào]
    C --> D{Thay đổi thiết kế?}
    D -- Có --> E[Cập nhật báo cáo: ca sử dụng, biểu đồ lớp, CSDL]
    D -- Không --> F
    E --> F[Viết / sửa ca kiểm thử trước]
    F --> G[Sửa mã nguồn]
    G --> H{Chạy toàn bộ kiểm thử<br/>đạt hết?}
    H -- Không --> G
    H -- Có --> I[Commit Git, triển khai]
    I --> J([Kết thúc])
```

### 6.3. Hạn chế và hướng phát triển

**Hạn chế:**

- Mỗi phòng chỉ lưu một người đứng tên hợp đồng, chưa quản lý từng người ở cùng (phục vụ khai báo tạm trú).
- Chưa có thanh toán trực tuyến; chủ trọ phải tự xác nhận khi nhận tiền.
- Người thuê đăng nhập bằng SĐT và 4 số cuối CCCD là đơn giản, chưa đủ an toàn nếu triển khai công khai trên Internet.
- Chưa giới hạn số lần đăng nhập sai.

**Hướng phát triển:**

- Quản lý danh sách người ở và xuất mẫu khai báo tạm trú.
- Tạo mã VietQR cho mỗi hóa đơn; gửi nhắc nợ tự động trước hạn.
- Hỗ trợ nhiều khu trọ, nhiều chủ trọ (thêm thực thể Khu trọ).
- Người thuê đặt mật khẩu riêng hoặc đăng nhập bằng mã OTP qua SMS.

---

## Kết luận

Bài làm đã đi qua đầy đủ tiến trình kỹ nghệ phần mềm cho bài toán quản lý phòng trọ:

- Khảo sát nghiệp vụ thực tế, rút ra 7 thực thể và 11 quy tắc nghiệp vụ.
- Phân tích theo hướng đối tượng: 11 yêu cầu chức năng, 7 yêu cầu phi chức năng, 17 ca sử dụng chia 5 gói, mô hình khái niệm và 6 thao tác hệ thống.
- Thiết kế kiến trúc 3 tầng, biểu đồ lớp, biểu đồ tuần tự, biểu đồ trạng thái, CSDL 8 bảng và 13 màn hình.
- Cài đặt thành ứng dụng web chạy được bằng Python, Streamlit và SQLite, áp dụng phong cách lập trình và lập trình tránh lỗi.
- Kiểm thử ở 3 mức với 55 ca tự động, dùng cả kỹ thuật hộp đen (phân lớp tương đương, giá trị biên, bảng quyết định) và hộp trắng (độ phức tạp Cyclomatic, đường cơ bản); tất cả đều đạt.
- Đề xuất kế hoạch bảo trì theo 4 loại và hướng phát triển.

## Tài liệu tham khảo

1. Khoa CNTT, Trường ĐH Kinh doanh và Công nghệ Hà Nội, *Bài giảng Kỹ nghệ phần mềm*, Chương 1–6.
2. Ian Sommerville, *Software Engineering*, 10th edition, Pearson, 2016.
3. Roger S. Pressman, Bruce R. Maxim, *Software Engineering: A Practitioner's Approach*, 9th edition, McGraw-Hill, 2019.
4. Tài liệu Streamlit: https://docs.streamlit.io
5. Tài liệu SQLite: https://www.sqlite.org/docs.html
6. Tài liệu pytest: https://docs.pytest.org
