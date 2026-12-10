# Phát triển Lá từ

Ứng dụng có hai điểm vào. Mở `index.html` để học ngoại tuyến. Chạy `python chat_server.py` để phục vụ cùng trang tại cổng 8718 và bật gia sư AI khi máy chủ có `OPENAI_API_KEY`.

## Phương pháp làm việc

1. Chuyển yêu cầu thành một tình huống học cụ thể và kết quả quan sát được. Với lỗi, tái hiện trên giao diện hiện tại trước khi sửa.
2. Tìm luồng đang xử lý hành vi đó trong `index.html` hoặc `chat_server.py`. Giữ tương thích với thẻ cá nhân, bộ ôn và lịch sử đã lưu trong localStorage.
3. Với thay đổi giao diện, đối chiếu `DESIGN.md`, sử dụng token CSS hiện có và kiểm tra tiếng Việt trên cả màn hình hẹp và rộng. Giữ luồng học cơ bản hoạt động khi mở tệp HTML trực tiếp.
4. Chạy các test liên quan trong `tests/`. Trước khi bàn giao, chạy toàn bộ bộ test theo README và ghi rõ kết quả thực tế. Với thay đổi hành vi người học nhìn thấy, cập nhật hướng dẫn tương ứng.

## Quy tắc dữ liệu và chatbot

- Thẻ gồm từ tiếng Anh, nghĩa tiếng Việt và câu ví dụ. Dùng cùng bộ dữ liệu cho tìm kiếm, lật thẻ và bài luyện.
- Giữ khóa AI trong biến môi trường máy chủ. Dùng phản hồi mô phỏng cho test tự động. Chỉ xác nhận kết nối AI thật sau khi nhận được câu trả lời từ dịch vụ.
- Hai skill trong `.claude/skills/` hướng dẫn thay đổi giao diện và kiểm thử. Cấu hình công cụ thiết kế và trình duyệt nằm trong `.mcp.json`.
