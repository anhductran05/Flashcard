# Lá từ – Flashcard học từ vựng tiếng Anh

Lá từ giúp người học tự kiểm tra khả năng nhớ nghĩa của 75 từ tiếng Anh. Bộ thẻ gồm năm chủ đề **Du lịch**, **Ẩm thực**, **Công việc**, **Học tập** và **Thiên nhiên**, mỗi chủ đề có 15 từ. Người học đọc từ ở mặt trước, tự đoán nghĩa rồi lật thẻ để đối chiếu với nghĩa tiếng Việt và một câu ví dụ tiếng Anh.

## Đối chiếu sáu yêu cầu của bài tập

| Yêu cầu | Minh chứng và cách kiểm tra |
| --- | --- |
| Luật và phương pháp phát triển | [CLAUDE.md](./CLAUDE.md) mô tả cách tái hiện lỗi, thay đổi, kiểm thử và bàn giao. |
| Skills | [flashcard-ui](./.claude/skills/flashcard-ui/SKILL.md) hướng dẫn triển khai giao diện. [flashcard-qa](./.claude/skills/flashcard-qa/SKILL.md) hướng dẫn kiểm tra luồng học và chatbot. Trong Claude Code có thể gọi `/flashcard-ui` và `/flashcard-qa`. |
| MCP | [.mcp.json](./.mcp.json) cấu hình Stitch cho thiết kế và Playwright cho thao tác trình duyệt. |
| Design system | [DESIGN.md](./DESIGN.md) lưu bảng token, kiểu chữ, bố cục và trạng thái tương tác. Các biến CSS tương ứng nằm ở đầu [index.html](./index.html). Design system đã được tạo trong [dự án Stitch Lá từ](https://stitch.withgoogle.com/projects/1506563503668323583), mã tài sản `47fbdc77777d43ff8ffdf613cdd74e8b`. Dự án Stitch riêng tư; bản Markdown dùng để đối chiếu khi chấm bài. |
| Test tự động | [Bộ test](./tests/) gồm kiểm thử giao diện và HTTP. [Workflow](./.github/workflows/tests.yml) cấu hình chạy khi push hoặc tạo pull request. |
| Chatbot AI | [chat_server.py](./chat_server.py) gọi OpenAI Responses API. Phần **Trợ lý từ vựng** bên dưới hướng dẫn bật AI và thử hội thoại nhiều lượt. |

### Dùng MCP trong môi trường phát triển

1. Để làm việc với thiết kế, đặt biến môi trường `STITCH_API_KEY` bằng khóa Stitch của người phát triển trước khi khởi động Claude Code.
2. Để điều khiển trình duyệt qua MCP, cần Node.js và Chrome. Chạy `npx -y @playwright/mcp@latest --headless --isolated --port 8931` trong một terminal và giữ terminal đó mở.
3. Mở Claude Code từ thư mục repo, cho phép các server của dự án rồi dùng `/mcp` để kiểm tra kết nối. Thử yêu cầu liệt kê dự án Stitch hoặc mở trang Flashcard bằng Playwright. Hai server phục vụ lúc phát triển; người học có thể mở HTML trực tiếp.

## Cách mở bài

Trên GitHub, mở trang chính của kho **Flashcard**, chọn **Code → Download ZIP**, rồi giải nén. Mở thư mục vừa giải nén và nhấp đúp vào `index.html` để chạy bài. Với kho riêng tư, giảng viên cần đăng nhập bằng tài khoản đã được cấp quyền.

Đặt `README.md` và [index.html](./index.html) trong cùng một thư mục. Nhấp đúp vào `index.html` để mở bằng trình duyệt. Trang hoạt động ngoại tuyến vì mã HTML, CSS, JavaScript và toàn bộ từ vựng đều nằm trong tệp này.

## Kiểm tra nhanh

| Thao tác | Kết quả mong đợi |
| --- | --- |
| Mở trang và giữ chủ đề **Du lịch**. | Thẻ đầu tiên hiển thị **journey** và chỉ báo **Thẻ 1 / 15**. |
| Nhấn vào thẻ **journey**. | Mặt sau hiển thị **hành trình** và câu “Our journey begins in Hanoi.” |
| Chọn **Thẻ tiếp**, rồi **Thẻ trước**. | Trang lần lượt hiển thị **luggage** và **journey**. |
| Chọn **Lưu để ôn**, rồi chọn **Ôn lại** trong danh sách chủ đề. | Từ **journey** xuất hiện trong bộ thẻ ôn tập. |
| Tải lại trang, chọn lại **Ôn lại**, rồi nhấn **Bỏ lưu** trên thẻ **journey**. | Từ đã lưu xuất hiện sau khi tải lại và được xóa khỏi bộ ôn tập khi nhấn **Bỏ lưu**. |

Danh sách ôn tập được lưu bằng `localStorage` của trình duyệt. Để kiểm tra việc lưu qua các lần mở trang, hãy dùng cùng trình duyệt, cùng địa chỉ và bật quyền lưu dữ liệu trang.

## Trắc nghiệm theo chủ đề

1. Chọn **Công việc** và nhấn **Làm trắc nghiệm**. Bài luyện có 15 câu theo thứ tự ngẫu nhiên. Mỗi câu yêu cầu chọn một trong bốn nghĩa tiếng Việt.
2. Thử chọn sai một câu. Trang hiển thị nghĩa đúng và câu ví dụ. Nhấn **Lưu từ này** để thêm từ vừa sai vào bộ **Ôn lại**.
3. Trả lời các câu còn lại và nhấn **Xem kết quả**. Điểm là số câu trả lời đúng trên tổng số câu. Chọn **Làm lại** để bắt đầu lượt mới.
4. Chọn **Về flashcard**, chuyển chủ đề sang **Ôn lại** và nhấn **Làm trắc nghiệm** để luyện riêng các từ đã lưu.


## Độ dài bài luyện, luyện gõ và tiến độ

- Chọn **Số câu luyện** (5, 10 hoặc 15) trước khi mở **Làm trắc nghiệm** hoặc **Luyện gõ từ**. Mỗi từ xuất hiện một lần trong lượt luyện. Nếu bộ **Ôn lại** có ít từ hơn số câu đã chọn, bài dùng tất cả từ đang có.
- Trong **Luyện gõ từ**, đọc nghĩa tiếng Việt, nhập từ hoặc cụm từ tiếng Anh rồi nhấn **Enter** hoặc **Kiểm tra**. Hệ thống bỏ qua khác biệt chữ hoa, chữ thường và khoảng trắng thừa.
- Để kiểm tra điểm, chọn bài gõ 5 câu, trả lời sai một câu và đúng bốn câu. Sau câu cuối, nhấn **Xem kết quả**. Mở **Tiến độ học tập** để kiểm tra điểm 4/5, thời điểm, chủ đề, chế độ và số lần sai của từ vừa luyện.
- Lịch sử ghi nhận khi đã trả lời câu cuối, được giữ trong cùng trình duyệt sau khi tải lại trang. Bài dở dang chưa được tính. Mục **Từ thường sai** tổng hợp cả hai chế độ, xếp theo số lần trả lời sai giảm dần.

## Trợ lý từ vựng

Mở **Trợ lý từ vựng** bên dưới phần tiến độ. Khi mở trực tiếp HTML, trợ lý tra trong 75 thẻ có sẵn. Thử nhập **journey nghĩa là gì?** để xem nghĩa và ví dụ.

Để trò chuyện với AI, mở PowerShell tại thư mục dự án. Cần Python 3 và khóa OpenAI API có hạn mức. Nhập khóa qua hộp nhập ẩn trong phiên PowerShell hiện tại:

~~~powershell
$env:OPENAI_API_KEY = [System.Net.NetworkCredential]::new('', (Read-Host 'OpenAI API key' -AsSecureString)).Password
python chat_server.py
~~~

Mở **http://127.0.0.1:8718/**. Khi trợ lý hiển thị **Gia sư AI**, hãy hỏi “Phân biệt journey và trip”, rồi hỏi tiếp “Cho tôi hai ví dụ”. Máy chủ dùng OpenAI Responses API với mô hình mặc định gpt-5-mini. Có thể đặt biến môi trường OPENAI_MODEL trước khi chạy để dùng mô hình khác hỗ trợ Responses API. Hội thoại chỉ nằm trong bộ nhớ của trang cho đến khi tải lại. Khóa nằm ở máy chủ. [Hướng dẫn OpenAI API](https://developers.openai.com/api/docs/quickstart)

## Thư viện và thẻ cá nhân

Mở **Thư viện từ và thẻ cá nhân**, nhập `hanh trinh` rồi chọn **Mở thẻ** ở kết quả **journey**. Có thể tìm theo tiếng Anh, nghĩa tiếng Việt hoặc tiếng Việt không dấu.

Chọn **Tạo hoặc sửa thẻ cá nhân**, nhập từ mới, nghĩa và câu ví dụ rồi nhấn **Lưu thẻ**. Chuyển chủ đề sang **Thẻ của tôi** để lật thẻ, luyện gõ hoặc làm trắc nghiệm. Hai nút **Sửa** và **Xóa** nằm cạnh từ cá nhân trong danh sách tìm kiếm. Các thẻ được lưu trong trình duyệt đang dùng.

## Kỹ năng kỹ thuật thể hiện trong bài

| Kỹ năng | Minh họa trong dự án |
| --- | --- |
| HTML và CSS responsive | Biểu mẫu có nhãn, nhóm nội dung thu gọn và bố cục thích ứng với chiều rộng màn hình. |
| JavaScript và DOM | Quản lý bộ thẻ, tìm kiếm tiếng Việt không dấu và cập nhật kết quả ngay khi nhập. |
| Lưu trữ trên trình duyệt | Dùng localStorage để lưu thẻ cá nhân, bộ ôn và lịch sử. |
| Python và HTTP API | Máy chủ tùy chọn nhận hội thoại, gọi OpenAI Responses API và trả kết quả cho giao diện. |
| Git, GitHub và kiểm thử | Quản lý phiên bản và kiểm tra luồng sử dụng qua trình duyệt. |

## Chạy test tự động

Dùng Python 3.12 và chạy các lệnh sau trong PowerShell tại thư mục dự án. Bộ test tự mở trình duyệt với dữ liệu riêng và tự khởi động máy chủ thử nghiệm trên một cổng trống.

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
~~~

Nếu muốn dùng Microsoft Edge đã cài trên Windows, đặt `$env:TEST_BROWSER_CHANNEL = 'msedge'` trước khi chạy test. Khi đó có thể bỏ qua bước tải Chromium.

Bốn test giao diện kiểm tra lật và lưu thẻ, tìm thẻ cá nhân không dấu và luyện gõ, chấm trắc nghiệm, cùng tra cứu ngoại tuyến. Ba test API kiểm tra luồng hội thoại có ngữ cảnh, tình huống thiếu khóa và câu hỏi trống. Phản hồi OpenAI được mô phỏng nên việc chạy test không cần khóa API hay phát sinh phí AI.

Workflow **Flashcard tests** trong tab **Actions** chạy khi push, mở hoặc cập nhật pull request, và hỗ trợ chạy thủ công.
