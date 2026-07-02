# TỔNG HỢP KẾT QUẢ KIỂM THỬ (WALKTHROUGH) - CORE ONBOARDING (PHẦN 3)

* **Tài liệu**: Tổng hợp báo cáo kiểm thử và chất lượng mã nguồn kiểm thử (Test Quality)
* **Phiên bản**: 1.2.0
* **Tác giả**: Senior QA Engineer
* **Trạng thái**: Review và Tối ưu hóa Clean Code hoàn tất (Completed)

---

## 1. CÁC TỆP MÃ NGUỒN KIỂM THỬ SAU KHI TỐI ƯU HÓA (CLEAN CODE)

Sau khi thực hiện đánh giá (review) mã nguồn kiểm thử, chúng tôi đã thực hiện tối ưu hóa cấu trúc code và bổ sung thêm các ca kiểm thử mới để đạt độ bao phủ (Test Coverage) cao nhất đối với toàn bộ dự án:

### A. Triển khai thêm các bộ kiểm thử bị thiếu (Tăng độ bao phủ)
1. **[AccountNumberGeneratorTest.java](file:///C:/Users/nguye/.gemini/antigravity/scratch/digitalbank-onboarding/src/test/java/com/digitalbank/onboarding/util/AccountNumberGeneratorTest.java)**
   * **Mục tiêu**: Kiểm tra lớp tiện ích sinh số tài khoản ngẫu nhiên.
   * **Các ca kiểm thử**: Kiểm tra độ dài số (10 ký tự), tiền tố `"99"`, định dạng số, và tính ngẫu nhiên/không trùng lặp khi chạy vòng lặp lớn (1.000 số liên tiếp).
2. **[AccountMapperTest.java](file:///C:/Users/nguye/.gemini/antigravity/scratch/digitalbank-onboarding/src/test/java/com/digitalbank/onboarding/mapper/AccountMapperTest.java)**
   * **Mục tiêu**: Kiểm tra logic chuẩn hóa và chuyển dịch mô hình dữ liệu giữa DTOs và Entity.
   * **Các ca kiểm thử**: Ánh xạ đầu vào null, ánh xạ request bình thường và kiểm tra sự chuẩn hóa (viết hoa họ tên, viết thường email, cắt khoảng trắng dư thừa đầu/cuối của các trường).

### B. Tối ưu hóa Clean Code & Bổ sung kịch bản kiểm thử trong các lớp cũ
3. **[AccountControllerTest.java](file:///C:/Users/nguye/.gemini/antigravity/scratch/digitalbank-onboarding/src/test/java/com/digitalbank/onboarding/controller/AccountControllerTest.java)**
   * **Bổ sung**: Ca kiểm thử xử lý `IllegalArgumentException` từ GlobalExceptionHandler (trả về HTTP 400 Bad Request).
   * **Clean Code**: Thay thế hardcode API path bằng hằng số `REGISTER_API_URL`.
4. **[AccountNumberServiceImplTest.java](file:///C:/Users/nguye/.gemini/antigravity/scratch/digitalbank-onboarding/src/test/java/com/digitalbank/onboarding/service/impl/AccountNumberServiceImplTest.java)**
   * **Clean Code**: Loại bỏ hoàn toàn hàm tự viết phức tạp (`anyStringOf`) và thay thế bằng cơ chế xác minh rõ ràng Mockito `verify(...)` từng giá trị độc lập, giúp code sạch hơn và dễ bảo trì.
5. **[AccountServiceTest.java](file:///C:/Users/nguye/.gemini/antigravity/scratch/digitalbank-onboarding/src/test/java/com/digitalbank/onboarding/service/AccountServiceTest.java)**
   * **Chi tiết**: Phân tách rõ ràng các kịch bản lỗi do trùng SĐT, trùng Email, hay trùng CCCD với Javadocs bằng tiếng Việt rõ ràng.

---

## 2. HƯỚNG DẪN XÁC MINH & CHẠY LỆNH

Bạn hãy thực hiện lệnh Maven dưới đây để chạy và kiểm chứng toàn bộ các bài kiểm thử:

```bash
mvn test
```
