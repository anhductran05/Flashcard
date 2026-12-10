---
name: flashcard-qa
description: Kiểm tra hồi quy các luồng học, bộ thẻ cá nhân, lịch sử và trợ lý từ vựng trong dự án Lá từ.
---

Chọn test theo đường đi của người dùng. Với thẻ cá nhân, tạo từ trong một ngữ cảnh trình duyệt mới, tải lại, tìm bằng tiếng Việt không dấu và dùng thẻ trong một bài luyện. Với chấm điểm, kiểm tra điểm cuối lượt và lịch sử sau khi tải lại.

Test giao diện nằm trong tests/test_browser.py. Test HTTP trong tests/test_chat.py dùng cổng được hệ điều hành cấp và mô phỏng yêu cầu gửi đến OpenAI. Dùng Playwright MCP để điều tra lỗi tương tác, sau đó đưa trường hợp tái hiện phù hợp vào bộ test chạy được trong CI.

Từ thư mục dự án, dùng môi trường trong README để chạy `python -m unittest discover -s tests -v`. Báo riêng kết quả test với dịch vụ mô phỏng và kết quả kiểm tra AI thật nếu có.
