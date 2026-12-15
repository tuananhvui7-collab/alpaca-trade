# Kế hoạch 1 giờ: API bốc thăm việc vui

## Mục tiêu

Xây dựng API lưu các hoạt động vui, ngắn gọn trong SQLite và chọn ngẫu nhiên một hoạt động khi được yêu cầu. Dự án luyện FastAPI, Pydantic, SQLAlchemy, clean code, middleware và CORS.

Ví dụ hoạt động: nghe một bài nhạc mới, đi lấy nước, vẽ nguệch ngoạc trong 2 phút.

## Phạm vi

- SQLite lưu dữ liệu sau khi tắt ứng dụng.
- Mỗi hoạt động có `id`, `title`, `category`, `difficulty`, `created_at`.
- `category` có thể là `relax`, `creative`, `movement`; `difficulty` từ 1 đến 3.
- Chưa làm đăng nhập, frontend, migration hay database server.

## Lịch thực hiện

| Thời gian | Việc cần làm | Kết quả |
|---|---|---|
| 0–5 phút | Cài FastAPI, Uvicorn, SQLAlchemy; tạo app chạy được | Mở được `/docs` |
| 5–12 phút | Tạo cấu trúc thư mục và cấu hình SQLite/session | App kết nối được database |
| 12–20 phút | Tạo model SQLAlchemy và Pydantic schemas | Có bảng và kiểm tra input |
| 20–32 phút | Làm service và router cho danh sách, xem chi tiết, thêm hoạt động | CRUD phần đọc/tạo hoạt động hoạt động |
| 32–40 phút | Thêm endpoint bốc ngẫu nhiên | `GET /ideas/random` trả về một hoạt động lưu trong DB |
| 40–46 phút | Thêm cập nhật và xóa, xử lý `404` | Hoàn thành CRUD cơ bản |
| 46–52 phút | Viết middleware request ID và thời gian xử lý | Response có `X-Request-ID`, `X-Process-Time` |
| 52–56 phút | Cấu hình CORS cho origin frontend dự kiến | Frontend được phép gọi API |
| 56–60 phút | Thử các luồng trong Swagger `/docs` | Thêm, xem, bốc thăm, sửa, xóa được |

## Cấu trúc đề xuất

```text
app/
  main.py          # Tạo app, middleware, CORS, đăng ký router
  database.py      # Engine, SessionLocal, dependency lấy DB session
  models.py        # SQLAlchemy model Idea
  schemas.py       # Pydantic schemas tạo/cập nhật/trả về
  services/
    ideas.py       # Nghiệp vụ và truy vấn database
  routers/
    ideas.py       # Các endpoint HTTP
```

Giữ router mỏng: nhận request, gọi service, trả kết quả. Đặt truy vấn và quy tắc nghiệp vụ trong service; model mô tả bảng SQLite; schema kiểm tra dữ liệu API.

## Endpoint

| Method | Đường dẫn | Mô tả |
|---|---|---|
| `GET` | `/ideas` | Liệt kê hoạt động |
| `GET` | `/ideas/{idea_id}` | Xem một hoạt động |
| `GET` | `/ideas/random` | Chọn ngẫu nhiên một hoạt động trong database |
| `POST` | `/ideas` | Thêm hoạt động |
| `PATCH` | `/ideas/{idea_id}` | Cập nhật thông tin hoạt động |
| `DELETE` | `/ideas/{idea_id}` | Xóa hoạt động |

Ví dụ body tạo hoạt động:

```json
{
  "title": "Nghe một bài nhạc mới",
  "category": "relax",
  "difficulty": 1
}
```

Pydantic cần kiểm tra `title` không rỗng và có giới hạn độ dài; `category` thuộc danh sách hợp lệ; `difficulty` nằm trong khoảng 1–3. Schema trả về cần cấu hình `from_attributes` để đọc SQLAlchemy model.

## Checklist hoàn thành

- [ ] Ứng dụng chạy bằng Uvicorn và mở được `/docs`.
- [ ] Bảng SQLite tự được tạo; dữ liệu vẫn còn sau khi khởi động lại.
- [ ] Input sai bị Pydantic từ chối.
- [ ] `GET /ideas/random` trả `404` nếu chưa có hoạt động nào.
- [ ] CRUD hoạt động và dùng status code phù hợp (`201`, `200`, `204`, `404`).
- [ ] Router không chứa truy vấn SQL hoặc nghiệp vụ dài.
- [ ] Response có `X-Request-ID` và `X-Process-Time`.
- [ ] CORS chỉ cho phép origin frontend dự kiến, chẳng hạn `http://localhost:3000`.
- [ ] Có thể thử toàn bộ API trong Swagger UI tại `/docs`.

## Nếu còn thời gian

Thêm lọc `GET /ideas?category=relax` hoặc chức năng chọn ngẫu nhiên theo danh mục. Làm phần này sau khi database và endpoint bốc thăm chạy ổn.
