# Wiki YouTube

**Ghi lại những gì học được về làm kênh và làm video YouTube.**

Đọc tại: https://nvminhtu.github.io/youtube-wiki/

Cả wiki là **một trang**: `docs/index.md`. Trắc nghiệm cuối bài nằm ở `quiz.yml`.

## Thêm nội dung

1. Mở `docs/index.md`, thêm ý vào đúng mục `##` đang có. Ý đã có thì sửa chỗ cũ, không viết lại lần hai.
2. Chỉ thêm mục `##` mới khi không mục nào hợp. Mục lục tự sinh.
3. Mục nào là bài học thì thêm một dòng vào `bai` ở đầu file:
    - `id`: chữ thường không dấu, **không đổi về sau** vì app nhớ bài đã học theo `id`.
    - `muc`: đúng tên mục `##`. Đổi tên mục thì đổi cả ở đây.
    - `phut`: số phút đọc. `viec`: một việc để làm sau khi đọc.
    - `mo`: trang mở trong app, để trống được. Các tên dùng được ghi ngay trên danh sách.
    - `icon`: tên file trong `docs/images/icons/`, để trống được.
4. Bài mới thì thêm câu hỏi vào `quiz.yml`, khoá là `id` của bài. Sửa nội dung bài thì xem lại câu hỏi có còn đúng không.
5. Đổi ngày `cap_nhat` ở đầu file, commit vào `main`. GitHub tự build và đăng.

## Lưu ý khi viết

- Repo này **công khai**. Không ghi key, mật khẩu, thông tin khách hay kế hoạch riêng.
- Chỉ dùng Markdown thường. App đọc trang qua `wiki.json` nên không hiểu các khối `!!!`, `???`, `===`. Build sẽ báo lỗi nếu có.
- Không viết tiêu đề cấp 1 (`#`), tên trang lấy từ `title`.
- Ảnh để ở `docs/images/`, chỉ dùng ảnh mình có quyền dùng.
- Icon bài học lấy từ [Material Design Icons](https://github.com/Templarian/MaterialDesign) (giấy phép Apache 2.0), chỉ đổi màu.
- Số liệu phải có nguồn và ngày đo.

## Xem thử trên máy

```bash
pip install -r requirements.txt
mkdocs serve
```
