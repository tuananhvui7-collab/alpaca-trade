tôi ghi (học nhiều hơn)
 - Middleware là 1 hàm tiền và hậu xử lý 1 request. (tức là lớp xử lý này nó chứa cả việc nhận request và trả response)
- Xử lý trên mọi Endpoint. 

HTTPRequest -> Middleware -> ... HTTPResponse -> Middleware-> JsonResponse (HTTP response) 

Middleware có 2 loại trong FastAPI: có sẵn và tự custom. 

Ví dụ: thêm thời gian xử lý cho response headers.

    (Payload với header là gì.  Trong ngữ cảnh của API. 
    - Response body là Payload, những dữ liệu chính mà Server gửi cho Client
    - Response Headers là header, metadata (thông tin đi kèm) về Payload(phản hồi). Middleware ví dụ trên bổ sung thêm thông tin header: thời gian xử lý request, không nằm trong nội dung chính của dữ liệu.)



---
AI GHI 
    Trong *FastAPI*, **Middleware** đóng vai trò là các hàm trung gian được sử dụng để can thiệp vào quy trình xử lý *request* và *response* của ứng dụng. Cụ thể, bạn cần sử dụng *Middleware* vì các lý do sau (1:59:34 - 2:00:50):

    *   **Tiền xử lý (Pre-processing):** Middleware cho phép thực hiện các hành động trước khi *request* đi đến *endpoint* chính, ví dụ như kiểm tra quyền truy cập, xác thực hoặc chuẩn bị dữ liệu cần thiết.
    *   **Hậu xử lý (Post-processing):** Middleware có thể can thiệp sau khi *endpoint* đã xử lý xong và tạo ra kết quả, nhưng trước khi kết quả đó được gửi về cho *client*. Điều này hữu ích cho việc ghi nhật ký (*logging*), đo lường thời gian thực thi của *request* (2:04:05 - 2:05:00), hoặc chỉnh sửa thông tin *header* trong *response*.
    *   **Cấu hình bảo mật (CORS):** Middleware đặc biệt quan trọng để cấu hình *CORS* (*Cross-Origin Resource Sharing*), giúp quản lý việc cho phép hoặc chặn các *domain* khác truy cập vào *API* của bạn, đảm bảo tính bảo mật cho ứng dụng web (2:08:29 - 2:10:00).

    Nói tóm lại, *Middleware* giúp bạn tập trung hóa các chức năng cần thực hiện trên toàn bộ ứng dụng thay vì phải lặp lại logic đó ở từng *endpoint* riêng lẻ.
---


CORS MIDDLEWARE (Cross-origin resource sharing)
-  CORS là cơ chế, chính sách bảo mật của trình duyệt, tránh để người dùng thực hiện yêu cầu đến 1 domain khác với domain hiện tại để tránh việc bị hacker đánh cắp thông tin.

Eg: Vấn đề: Nếu ứng dụng web của bạn (ví dụ: example.com) cần gọi API được lưu trữ ở một domain khác (ví dụ: api.example.com), trình duyệt sẽ chặn yêu cầu này theo mặc định vì hai nguồn này khác nhau 

Lưu ý:  Chính sách Same-Origin Policy chỉ áp dụng khi một đoạn mã JavaScript đang chạy trên trang này cố gắng gửi một yêu cầu HTTP đến một tên miền khác để lấy dữ liệu (API).
Người dùng dùng trình duyệt sẽ được goi là điều hướng.
- whilelist là danh sách các domain được phép truy cập vào API của bạn .
- Kiểm tra tiền xử lý: Khi có một request gửi tới, CORS Middleware sẽ kiểm tra xem origin của request đó có nằm trong danh sách trắng hay không. Nếu có, nó cho phép request đi tiếp tới endpoint; nếu không, nó sẽ chặn yêu cầu đó lại