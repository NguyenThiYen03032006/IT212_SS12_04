# Prompt_Test_Design.md

# Bài 04 - AI Assisted Testing
## Thiết kế Test Case, Mock Data và Unit Test bằng Antigravity

---

# Prompt 1 - Thiết lập vai trò

Bạn hãy đóng vai một Senior QA Engineer kiêm Test Automation Engineer có hơn 10 năm kinh nghiệm trong lĩnh vực FinTech và Ngân hàng số.

Bạn thành thạo:

- ISTQB Test Design
- Boundary Value Analysis
- Equivalence Partitioning
- Decision Table
- JUnit 5
- Mockito
- Spring Boot Testing

Nhiệm vụ của bạn là thiết kế tài liệu kiểm thử và viết Unit Test cho hệ thống eKYC.

Yêu cầu:

- Trình bày chuyên nghiệp.
- Sử dụng bảng Markdown.
- Nếu thiếu thông tin thì đưa ra giả định hợp lý.

---

# Prompt 2 - Phân tích API

Đây là API cần kiểm thử.

API:

POST /api/accounts/register

Input:

- fullName
- phone
- email
- citizenId

Output:

- accountId
- accountNumber
- status

Validation:

- fullName: NotBlank
- phone: NotBlank
- email: Email
- citizenId: đúng 12 chữ số

Business Rule:

- citizenId không được trùng
- email không được trùng
- phone không được trùng

Hãy phân tích và xác nhận đã hiểu trước khi tạo Test Case.

---

# Prompt 3 - Sinh Positive Test Case

Hãy đóng vai QA Engineer.

Thiết kế Positive Test Case cho chức năng Đăng ký tài khoản.

Mỗi Test Case gồm:

- TC ID
- Test Scenario
- Input
- Test Steps
- Expected Result
- Priority

Chỉ sinh các trường hợp hợp lệ.

---

# Prompt 4 - Sinh Negative Test Case

Tiếp tục thiết kế Negative Test Case.

Bao gồm tối thiểu các trường hợp:

- fullName để trống
- phone để trống
- email để trống
- email sai định dạng
- phone sai định dạng
- citizenId sai định dạng
- citizenId thiếu số
- citizenId thừa số
- citizenId chứa ký tự
- email đã tồn tại
- phone đã tồn tại
- citizenId đã tồn tại

Trình bày dưới dạng bảng.

---

# Prompt 5 - Sinh Boundary Test Case

Thiết kế Boundary Test Case cho từng trường:

- fullName
- phone
- email
- citizenId

Áp dụng Boundary Value Analysis.

Mỗi Test Case gồm:

- TC ID
- Boundary
- Input
- Expected Result

---

# Prompt 6 - Review Test Coverage

Hãy đóng vai QA Lead.

Review bộ Test Case vừa tạo.

Đánh giá:

- Functional Coverage
- Validation Coverage
- Boundary Coverage
- Exception Coverage

Đưa ra:

- Điểm mạnh
- Điểm yếu
- Test Case còn thiếu

Trình bày dạng bảng.

---

# Prompt 7 - Sinh Mock Data CSV

Hãy sinh dữ liệu kiểm thử giả lập.

Yêu cầu:

- 50 khách hàng
- Xuất đúng định dạng CSV
- UTF-8

Các cột:

- fullName
- phone
- email
- citizenId

Yêu cầu dữ liệu:

- Tên tiếng Việt
- Số điện thoại Việt Nam
- Email hợp lệ
- CCCD gồm đúng 12 chữ số
- Không trùng lặp

---

# Prompt 8 - Kiểm tra Mock Data

Hãy kiểm tra bộ dữ liệu CSV vừa sinh.

Đánh giá:

- Có dữ liệu trùng không?
- Email hợp lệ?
- Phone hợp lệ?
- citizenId đúng 12 số?

Nếu phát hiện lỗi hãy tự sửa.

---

# Prompt 9 - Sinh Unit Test cho Service

Đây là AccountService và AccountServiceImpl của Bài 03.

[Dán code AccountService và AccountServiceImpl]

Hãy viết class Unit Test.

Yêu cầu:

- JUnit 5
- Mockito
- @ExtendWith(MockitoExtension.class)

Kiểm thử các trường hợp:

- Đăng ký thành công
- citizenId trùng
- email trùng
- phone trùng
- Validation lỗi

Có JavaDoc.

Có comment tiếng Việt.

---

# Prompt 10 - Sinh Unit Test cho Controller

Đây là AccountController của Bài 03.

[Dán code AccountController]

Hãy viết Unit Test.

Sử dụng:

- @WebMvcTest
- MockMvc
- Mockito

Kiểm thử:

- HTTP 201
- HTTP 400
- Validation Error
- JSON Response

Có JavaDoc.

Có comment tiếng Việt.

---

# Prompt 11 - Review Unit Test

Hãy review toàn bộ Unit Test.

Đánh giá:

- Test Coverage
- Mocking
- Readability
- Maintainability

Cho biết:

- Điểm mạnh
- Điểm yếu
- Đề xuất cải tiến

Trình bày dạng bảng.

---

# Prompt 12 - Refactor Unit Test

Hãy refactor Unit Test theo các yêu cầu sau:

- Giảm code lặp.
- Tăng Test Coverage lên trên 90%.
- Bổ sung test cho IllegalArgumentException.
- Bổ sung test cho Validation Error.
- Bổ sung Verify Mockito để kiểm tra Repository được gọi đúng số lần.
- Bổ sung test cho accountNumber được sinh tự động.
- Viết code rõ ràng hơn theo Clean Code.

---

# Prompt 13 - Tổng hợp tài liệu kiểm thử

Hãy tổng hợp toàn bộ kết quả thành một tài liệu QA Test Design hoàn chỉnh.

Bao gồm:

# 1. Test Cases

## Positive Test Cases

## Negative Test Cases

## Boundary Test Cases

# 2. Mock Data

Đính kèm dữ liệu CSV.

# 3. Unit Test

- AccountServiceTest
- AccountControllerTest

# 4. QA Review

- Test Coverage
- Nhận xét
- Đề xuất cải tiến

Xuất dưới dạng Markdown chuyên nghiệp, sẵn sàng chuyển sang Word hoặc PDF.