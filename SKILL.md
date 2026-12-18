---
name: ent-company-type-conversion
description: >-
  Kích hoạt khi: Công ty TNHH 1TV nhận thêm thành viên góp vốn mới nên phải chuyển đổi sang TNHH 2TV hoặc Công ty Cổ phần. Hướng dẫn quy trình chuyển đổi loại hình doanh nghiệp giữa Công ty TNHH 1TV, Công ty TNHH 2TV và Công ty Cổ phần (hoặc từ DNTN sang TNHH/CTCP), bảo đảm kế thừa liên tục mã số thuế, hợp đồng và nghĩa vụ thuế. Đầu ra: Nghị quyết/Quyết định và Biên bản họp thông qua việc chuyển đổi loại hình doanh nghiệp.
---

# Chuyển đổi loại hình doanh nghiệp (TNHH sang Cổ phần và ngược lại)

> **Nhóm chuyên môn:** Pháp lý Doanh nghiệp & Đăng ký Kinh doanh | **Repository:** `vbc-official/ent-company-type-conversion`

## 1. Khi nào kích hoạt
- Công ty TNHH 1TV nhận thêm thành viên góp vốn mới nên phải chuyển đổi sang TNHH 2TV hoặc Công ty Cổ phần.
- Công ty TNHH 2TV giảm xuống chỉ còn 01 thành viên (phải chuyển sang TNHH 1TV trong vòng 15 ngày) hoặc muốn IPO/huy động nhiều cổ đông nên chuyển sang Công ty Cổ phần.
- Công ty Cổ phần giảm xuống dưới 03 cổ đông nên phải chuyển đổi sang Công ty TNHH.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Luật Doanh nghiệp số 59/2020/QH14 (Điều 202, 203, 204, 205 về Chuyển đổi loại hình doanh nghiệp).
- Nghị định hướng dẫn về đăng ký doanh nghiệp hiện hành.
- Luật Quản lý thuế và hướng dẫn về xử lý hóa đơn, quyết toán thuế khi chuyển đổi loại hình.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Loại hình hiện tại và loại hình đích** | Xác định rõ cặp chuyển đổi (TNHH 1TV <-> TNHH 2TV <-> Cổ phần, hoặc DNTN -> TNHH/CTCP). |
| **Lý do và phương thức chuyển đổi** | Do chuyển nhượng vốn, tiếp nhận thành viên/cổ đông mới, hay chuyển đổi không thay đổi chủ sở hữu. |
| **Danh sách thành viên/cổ đông mới** | Thông tin pháp lý và tỷ lệ sở hữu vốn của tất cả các bên sau chuyển đổi. |
| **Tình trạng thuế và hóa đơn** | Mã số thuế hiện tại, tình trạng quyết toán thuế và hóa đơn điện tử đang sử dụng. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Xác định phương án chuyển đổi và cơ cấu quản trị mới
  - Lập phương án chuyển đổi (kết hợp nhận vốn góp mới hoặc chuyển nhượng vốn hiện hữu nếu có).
  - Thiết kế lại cơ cấu tổ chức quản trị và Điều lệ mới phù hợp với loại hình doanh nghiệp đích.

### Bước 2: Thông qua Quyết định chuyển đổi và ký giao dịch vốn
  - Tổ chức họp và ban hành Quyết định chuyển đổi loại hình doanh nghiệp của Chủ sở hữu / HĐTV / ĐHĐCĐ.
  - Hoàn tất Hợp đồng chuyển nhượng vốn (và kê khai thuế chuyển nhượng nếu phát sinh) hoặc biên bản góp vốn bổ sung.

### Bước 3: Soạn thảo và nộp hồ sơ đăng ký chuyển đổi
  - Chuẩn bị Giấy đề nghị đăng ký doanh nghiệp (theo loại hình mới), Điều lệ công ty mới, Danh sách thành viên/cổ đông mới và hồ sơ chuyển nhượng/góp vốn kèm theo.
  - Nộp hồ sơ trực tuyến trong thời hạn luật định (10 ngày kể từ ngày hoàn thành chuyển đổi hoặc 15 ngày đối với trường hợp TNHH 2TV chỉ còn 1 thành viên).

### Bước 4: Nhận Giấy chứng nhận ĐKDN mới và khắc lại con dấu
  - Nhận Giấy chứng nhận ĐKDN với mã số doanh nghiệp giữ nguyên và loại hình doanh nghiệp mới.
  - Thực hiện khắc lại con dấu pháp nhân mới (vì tên loại hình trên con dấu đã thay đổi từ TNHH sang Cổ phần hoặc ngược lại).

### Bước 5: Đồng bộ hóa đơn, ngân hàng, đối tác và kế toán
  - Cập nhật tên loại hình mới trên hóa đơn điện tử, chữ ký số, tài khoản ngân hàng, bảo hiểm xã hội và các giấy phép con.
  - Thông báo kế thừa hợp đồng kinh tế, hợp đồng lao động với đối tác và người lao động (mã số thuế không đổi).

## 5. Công thức & Quy tắc kiểm soát
- Nguyên tắc kế thừa toàn bộ: Công ty chuyển đổi đương nhiên kế thừa toàn bộ các quyền và lợi ích hợp pháp, chịu trách nhiệm về các khoản nợ, gồm cả nợ thuế, hợp đồng lao động và các nghĩa vụ khác của công ty được chuyển đổi.
- Thời hạn bắt buộc khi TNHH 2TV còn 1 thành viên hoặc CTCP còn dưới 3 cổ đông: Phải làm thủ tục chuyển đổi loại hình trong vòng 15 ngày kể từ ngày hoàn thành việc chuyển nhượng/giảm số lượng thành viên.
- Quy tắc quyết toán thuế: Trường hợp chuyển đổi loại hình có kế thừa toàn bộ nghĩa vụ thuế thì không bắt buộc quyết toán thuế trước khi chuyển đổi (trừ trường hợp chuyển đổi từ doanh nghiệp nhà nước hoặc doanh nghiệp có yếu tố đặc thù theo luật thuế).

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Nộp hồ sơ thay đổi thành viên nhưng quên tích chọn và nộp bộ biểu mẫu chuyển đổi loại hình khi số lượng thành viên giảm xuống 1 hoặc tăng lên thành Cổ phần.
- [!] Quên khắc lại con dấu khi đổi từ 'Công ty TNHH' sang 'Công ty Cổ phần' (hoặc ngược lại), dẫn đến sử dụng dấu sai tên doanh nghiệp.
- [!] Chưa thực hiện kê khai thuế chuyển nhượng vốn (20% hoặc 0,1%) trước khi nộp hồ sơ chuyển đổi có kèm chuyển nhượng.

### Checklist đầu ra bắt buộc
- [ ] Nghị quyết/Quyết định và Biên bản họp thông qua việc chuyển đổi loại hình doanh nghiệp.
- [ ] Giấy đề nghị đăng ký doanh nghiệp và Điều lệ công ty theo loại hình mới.
- [ ] Danh sách thành viên/cổ đông mới và hồ sơ giao dịch vốn (chuyển nhượng/góp thêm).
- [ ] Checklist đồng bộ con dấu, hóa đơn điện tử, chữ ký số, ngân hàng và giấy phép con.
