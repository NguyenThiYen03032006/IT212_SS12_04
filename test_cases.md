# TÀI LIỆU THIẾT KẾ TEST CASE - HỆ THỐNG ONBOARDING NGÂN HÀNG SỐ

* **Tài liệu**: Thiết kế Test Case Chi tiết cho API `POST /api/accounts/register`
* **Phiên bản**: 1.0.0
* **Tác giả**: Senior QA Engineer (10+ Years Experience in Digital Banking)
* **Ngày tạo**: 2026-07-02
* **Trạng thái**: Chờ duyệt (Pending Approval)

---

## 1. PHƯƠNG PHÁP & CHIẾN LƯỢC KIỂM THỬ

Để đảm bảo chất lượng hệ thống Core Onboarding của Ngân hàng số, chúng tôi áp dụng các kỹ thuật thiết kế test case sau:
1. **Phân vùng tương đương (Equivalence Partitioning)**: Chia dữ liệu đầu vào thành các nhóm hợp lệ và không hợp lệ (ví dụ: định dạng SĐT Việt Nam, định dạng Email RFC).
2. **Phân tích giá trị biên (Boundary Value Analysis)**: Tập trung vào các điểm biên nhạy cảm như độ dài CCCD (11, 12, 13 ký tự số) và độ dài số điện thoại (9, 10, 11 ký tự số).
3. **Kiểm thử dựa trên nghiệp vụ (State/Transition & Business Rules)**: Tập trung vào kiểm tra ràng buộc duy nhất (Unique Constraints) trên Database (CCCD, SĐT, Email) và cơ chế tự động thử lại (Retry Mechanism) khi trùng số tài khoản.

---

## 2. BẢNG CHI TIẾT TEST CASES

### 2.1. Nhóm Positive Test Cases (Kiểm thử chức năng thành công)

| TC ID | Test Scenario | Input (JSON Payload) | Expected Result (HTTP Status & Response Body) |
|---|---|---|---|
| **TC-POS-01** | Đăng ký mở tài khoản thành công với đầy đủ thông tin hợp lệ (Happy Path). | `{ "fullName": "Nguyen Van A", "phone": "0987654321", "email": "nguyenvana@gmail.com", "citizenId": "123456789012" }` | **HTTP 201 Created**<br>Trả về `accountId` (UUID), `accountNumber` (sinh ngẫu nhiên bắt đầu bằng "99"), và `status` = `"PENDING"`. Dữ liệu được lưu trữ chính xác trong DB. |
| **TC-POS-02** | Đăng ký thành công và hệ thống chuẩn hóa viết hoa tên của khách hàng (Normalized Name). | `{ "fullName": "   nguyen thi b  ", "phone": "0912345678", "email": "nguyenthib@gmail.com", "citizenId": "987654321098" }` | **HTTP 201 Created**<br>Tài khoản được tạo thành công. Họ tên lưu trong DB được cắt khoảng trắng và viết hoa hoàn toàn: `"NGUYEN THI B"`. |
| **TC-POS-03** | Đăng ký thành công và hệ thống chuẩn hóa chữ thường cho Email (Normalized Email). | `{ "fullName": "Tran Van C", "phone": "0908765432", "email": "TRANVANC@GMAIL.COM  ", "citizenId": "555566667777" }` | **HTTP 201 Created**<br>Tài khoản được tạo thành công. Email lưu trong DB được chuẩn hóa thành chữ thường: `"tranvanc@gmail.com"`. |
| **TC-POS-04** | Đăng ký thành công khi có trùng lặp số tài khoản ảo lần đầu nhưng sinh lại (Retry) thành công ở lần tiếp theo. | `{ "fullName": "Le Van D", "phone": "0398765432", "email": "levand@gmail.com", "citizenId": "111122223333" }` | **HTTP 201 Created**<br>Hệ thống tự động sinh số tài khoản mới không bị trùng, hoàn tất đăng ký thành công sau số lần retry < 10. |

### 2.2. Nhóm Negative Test Cases (Kiểm thử lỗi validation đầu vào & nghiệp vụ)

| TC ID | Test Scenario | Input (JSON Payload) | Expected Result (HTTP Status & Response Body) |
|---|---|---|---|
| **TC-NEG-01** | Họ tên (`fullName`) bị bỏ trống (Null/Empty/Whitespace). | `{ "fullName": "  ", "phone": "0987654321", "email": "a@gmail.com", "citizenId": "123456789012" }` | **HTTP 400 Bad Request**<br>Thông báo lỗi: `"Họ và tên chủ tài khoản không được để trống."` |
| **TC-NEG-02** | Số điện thoại (`phone`) bị bỏ trống. | `{ "fullName": "Nguyen Van A", "phone": "", "email": "a@gmail.com", "citizenId": "123456789012" }` | **HTTP 400 Bad Request**<br>Thông báo lỗi: `"Số điện thoại đăng ký không được để trống."` |
| **TC-NEG-03** | Số điện thoại (`phone`) sai định dạng Việt Nam (bắt đầu bằng đầu số lạ, ví dụ: 01, 02, 04, v.v.). | `{ "fullName": "Nguyen Van A", "phone": "0234567890", "email": "a@gmail.com", "citizenId": "123456789012" }` | **HTTP 400 Bad Request**<br>Thông báo lỗi: `"Số điện thoại không đúng định dạng Việt Nam..."` |
| **TC-NEG-04** | Địa chỉ `email` bị bỏ trống. | `{ "fullName": "Nguyen Van A", "phone": "0987654321", "email": "", "citizenId": "123456789012" }` | **HTTP 400 Bad Request**<br>Thông báo lỗi: `"Địa chỉ email không được để trống."` |
| **TC-NEG-05** | Địa chỉ `email` sai định dạng quốc tế (thiếu `@`, thiếu domain, v.v.). | `{ "fullName": "Nguyen Van A", "phone": "0987654321", "email": "nguyenvana_gmail.com", "citizenId": "123456789012" }` | **HTTP 400 Bad Request**<br>Thông báo lỗi: `"Địa chỉ email không hợp lệ hoặc sai định dạng."` |
| **TC-NEG-06** | Số CCCD (`citizenId`) bị bỏ trống. | `{ "fullName": "Nguyen Van A", "phone": "0987654321", "email": "a@gmail.com", "citizenId": "" }` | **HTTP 400 Bad Request**<br>Thông báo lỗi: `"Số CCCD định danh không được để trống."` |
| **TC-NEG-07** | Số CCCD (`citizenId`) chứa ký tự chữ cái không hợp lệ. | `{ "fullName": "Nguyen Van A", "phone": "0987654321", "email": "a@gmail.com", "citizenId": "12345678901A" }` | **HTTP 400 Bad Request**<br>Thông báo lỗi: `"Số CCCD không hợp lệ. Phải bao gồm đúng 12 chữ số."` |
| **TC-NEG-08** | Trùng lặp số CCCD (`citizenId`) đã tồn tại trong cơ sở dữ liệu. | `{ "fullName": "Tran Nguyen A", "phone": "0977777777", "email": "trana@gmail.com", "citizenId": "123456789012" }` *(Giả định CCCD này đã được đăng ký trước đó)* | **HTTP 409 Conflict** (hoặc Custom Error)<br>Thông báo lỗi: `"Số CCCD này đã được đăng ký tài khoản trên hệ thống."` |
| **TC-NEG-09** | Trùng lặp số điện thoại (`phone`) đã tồn tại trong cơ sở dữ liệu. | `{ "fullName": "Tran Nguyen A", "phone": "0987654321", "email": "trana@gmail.com", "citizenId": "999999999999" }` *(Giả định số điện thoại đã được đăng ký)* | **HTTP 409 Conflict** (hoặc Custom Error)<br>Thông báo lỗi: `"Số điện thoại này đã được đăng ký tài khoản trên hệ thống."` |
| **TC-NEG-10** | Trùng lặp địa chỉ `email` đã tồn tại trong cơ sở dữ liệu. | `{ "fullName": "Tran Nguyen A", "phone": "0977777777", "email": "nguyenvana@gmail.com", "citizenId": "999999999999" }` *(Giả định email đã được đăng ký)* | **HTTP 409 Conflict** (hoặc Custom Error)<br>Thông báo lỗi: `"Địa chỉ email này đã được đăng ký tài khoản trên hệ thống."` |
| **TC-NEG-11** | Lỗi cạn kiệt kho số tài khoản (Retry Generator quá 10 lần vẫn trùng lặp). | `{ "fullName": "Nguyen Van B", "phone": "0966666666", "email": "nguyenvanb@gmail.com", "citizenId": "888888888888" }` | **HTTP 500 Internal Server Error**<br>Thông báo lỗi: `"Hệ thống ngân hàng tạm thời không thể sinh số tài khoản mới. Vui lòng thử lại sau."` |

### 2.3. Nhóm Boundary Test Cases (Kiểm thử các giá trị biên)

| TC ID | Test Scenario | Input (JSON Payload) | Expected Result (HTTP Status & Response Body) |
|---|---|---|---|
| **TC-BND-01** | Số CCCD (`citizenId`) dưới biên hợp lệ (đúng **11** chữ số). | `{ "fullName": "Nguyen Van A", "phone": "0987654321", "email": "a@gmail.com", "citizenId": "12345678901" }` | **HTTP 400 Bad Request**<br>Thông báo lỗi: `"Số CCCD không hợp lệ. Phải bao gồm đúng 12 chữ số."` |
| **TC-BND-02** | Số CCCD (`citizenId`) trên biên hợp lệ (đúng **13** chữ số). | `{ "fullName": "Nguyen Van A", "phone": "0987654321", "email": "a@gmail.com", "citizenId": "1234567890123" }` | **HTTP 400 Bad Request**<br>Thông báo lỗi: `"Số CCCD không hợp lệ. Phải bao gồm đúng 12 chữ số."` |
| **TC-BND-03** | Số điện thoại (`phone`) dưới biên hợp lệ (đúng **9** chữ số, ví dụ: 098765432). | `{ "fullName": "Nguyen Van A", "phone": "098765432", "email": "a@gmail.com", "citizenId": "123456789012" }` | **HTTP 400 Bad Request**<br>Thông báo lỗi: `"Số điện thoại không đúng định dạng Việt Nam..."` |
| **TC-BND-04** | Số điện thoại (`phone`) trên biên hợp lệ (đúng **11** chữ số, ví dụ: 09876543210). | `{ "fullName": "Nguyen Van A", "phone": "09876543210", "email": "a@gmail.com", "citizenId": "123456789012" }` | **HTTP 400 Bad Request**<br>Thông báo lỗi: `"Số điện thoại không đúng định dạng Việt Nam..."` |

---

## 3. THIẾT KẾ DỮ LIỆU KIỂM THỬ (TEST DATA SPECIFICATION)

Để chuẩn bị chạy Unit Test, chúng tôi chuẩn bị các tập dữ liệu giả lập (Mocking & Test Data) như sau:

### 3.1. Dữ liệu Request DTO Hợp lệ (Valid Requests)
* **`VALID_REQUEST_1`**:
  * Tên: `"Nguyen Van A"` (sau mapper: `"NGUYEN VAN A"`)
  * SĐT: `"0987654321"`
  * Email: `"nguyenvana@gmail.com"`
  * CCCD: `"123456789012"`
* **`VALID_REQUEST_2`** *(Cần chuẩn hóa khoảng trắng/viết hoa)*:
  * Tên: `"  Tran Thu Thao  "` (sau mapper: `"TRAN THU THAO"`)
  * SĐT: `"0399998888"`
  * Email: `"  THU.THAO@digitalbank.com  "` (sau mapper: `"thu.thao@digitalbank.com"`)
  * CCCD: `"999988887777"`

### 3.2. Dữ liệu đã tồn tại trong Hệ thống (Database Pre-existing Data)
* **Tài khoản đã đăng ký từ trước**:
  * `accountId`: `UUID.fromString("d3b07384-d113-49c3-a5f1-8bbdf46b1a37")`
  * `accountNumber`: `"9911223344"`
  * `fullName`: `"LE MINH CONG"`
  * `phone`: `"0912345678"`
  * `email`: `"leminhcong@gmail.com"`
  * `citizenId`: `"987654321098"`
  * `status`: `AccountStatus.PENDING`
