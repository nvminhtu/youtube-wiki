# Wiki YouTube

**Ghi lại những gì học được về làm kênh và làm video YouTube.**

Đọc tại: https://nvminhtu.github.io/youtube-wiki/

## Thêm một bài

1. Tạo file `docs/ten-bai.md`. Tên file dùng chữ thường không dấu, nối bằng gạch ngang. Tên này cũng là địa chỉ của bài.
2. Dán phần đầu sau, rồi viết nội dung bên dưới:

   ```yaml
   ---
   title: Tên bài
   mo_ta: Một câu nói bài này giúp được gì.
   nhom: Làm video AI
   thu_tu: 50
   cap_nhat: 2026-12-27
   ---
   ```

3. Commit vào `main`. GitHub tự build và đăng sau khoảng vài phút.

Menu, danh sách bài ở trang chủ và `wiki.json` tự sinh từ phần đầu này. Bài có `thu_tu` nhỏ đứng trước. Viết `nhom` mới là có nhóm mới.

## Lưu ý khi viết

- Repo này **công khai**. Không ghi key, mật khẩu, thông tin khách hay kế hoạch riêng.
- Chỉ dùng Markdown thường (tiêu đề, danh sách, bảng, link, ảnh). App đọc bài qua `wiki.json` nên không hiểu các khối `!!!`, `???`, `===`. Build sẽ báo lỗi nếu có.
- Không viết tiêu đề cấp 1 (`#`) trong bài, tên bài lấy từ `title`.
- Link sang bài khác: `[tên](ten-bai.md)`. Ảnh để ở `docs/images/`, chỉ dùng ảnh mình có quyền dùng.
- Số liệu phải có nguồn và ngày đo.

## Xem thử trên máy

```bash
pip install -r requirements.txt
mkdocs serve
```
