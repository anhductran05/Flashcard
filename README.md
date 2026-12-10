# Lá từ – Flashcard học từ vựng tiếng Anh

Lá từ giúp người học tự kiểm tra khả năng nhớ nghĩa của 75 từ tiếng Anh. Bộ thẻ gồm năm chủ đề **Du lịch**, **Ẩm thực**, **Công việc**, **Học tập** và **Thiên nhiên**, mỗi chủ đề có 15 từ. Người học đọc từ ở mặt trước, tự đoán nghĩa rồi lật thẻ để đối chiếu với nghĩa tiếng Việt và một câu ví dụ tiếng Anh.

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
