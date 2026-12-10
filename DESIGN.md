# Design System — Lá từ

## Overview
Lá từ là ứng dụng học từ vựng Anh–Việt. Mỗi lượt học đặt một từ hoặc một câu hỏi ở vị trí nổi bật nhất. Minh họa đồi và mặt trời chỉ xuất hiện trên thẻ học.

## Colors
| Token CSS | Giá trị | Vai trò |
| --- | --- | --- |
| --canvas | #112c28 | Nền trang |
| --on-canvas | #f6f2de | Chữ trên nền trang |
| --card | #e7ecd9 | Bề mặt thẻ học |
| --on-card | #183b34 | Chữ trên thẻ |
| --action | #f3e6c9 | Nút luyện tập và gửi tin |
| --focus | #e5794d | Viền điều khiển khi dùng bàn phím |
| --correct | #c2e2ae | Nền đáp án đúng |
| --incorrect | #ffd5c6 | Nền đáp án sai |

## Typography
Segoe UI, Arial, sans-serif. Thân bài 1rem, khoảng cách dòng 1.5. Tiêu đề chính từ 2rem đến 3.25rem, độ đậm 600. Giữ khoảng cách chữ tự nhiên cho dấu tiếng Việt.

## Layout
Khung chính rộng tối đa 1120px, lề ngang 5vw. Thẻ học bo góc 24px, các nhóm điều khiển dùng khoảng cách 12px. Ở chiều rộng từ 620px trở xuống, nút xuống dòng và minh họa nằm dưới nội dung thẻ.

## Components and interaction
- Flashcard hiển thị ngôn ngữ, từ và gợi ý lật thẻ. Nút Enter hoặc Space kích hoạt khi thẻ có focus.
- Câu hỏi trắc nghiệm hiển thị bốn lựa chọn. Sau khi chọn, khóa đáp án và hiển thị phản hồi bằng chữ cùng màu trạng thái.
- Ô nhập có nhãn riêng. Khi câu trả lời chỉ gồm khoảng trắng, trả focus về ô nhập và hiển thị hướng dẫn.
- Thư viện, tiến độ và trợ lý dùng vùng mở rộng có tiêu đề. Hội thoại thể hiện rõ người gửi và chế độ tra cứu hoặc AI.
