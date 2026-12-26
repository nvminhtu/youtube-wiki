---
title: Chia vai cho AI như một đoàn phim
mo_ta: Thay vì một câu lệnh dài, giao cho AI từng vai với một việc và một tiêu chí rõ ràng.
nhom: Làm video AI
thu_tu: 40
cap_nhat: 2026-12-27
---

Nhờ AI "làm cho tôi một video hay" thường ra kết quả chung chung. Chia thành từng vai thì mỗi lượt chỉ lo một việc, và dễ biết sai ở đâu.

| Vai | Việc | Câu hỏi phải trả lời |
| --- | --- | --- |
| Đạo diễn câu chuyện | Kiểm tra câu chuyện | Người xem có muốn biết chuyện gì xảy ra tiếp không? |
| Biên tập kịch bản | Sửa lời | Câu nào bỏ đi mà không mất ý? |
| Đạo diễn hình ảnh | Chọn phong cách hình | Các cảnh có cùng một thế giới không? |
| Phụ trách nhân vật | Giữ nhân vật nhất quán | Cảnh này có khớp ảnh mẫu không? |
| Quay phim | Chọn góc máy, chuyển động | Vì sao đặt máy ở đây? |
| Phụ trách âm thanh | Giọng, nhạc, hiệu ứng | Tắt nhạc đi thì cảnh có mất cảm xúc không? |
| Dựng phim | Ghép và chỉnh nhịp | Chỗ nào đang chậm? |
| Soát lỗi | Kiểm tra lần cuối | Còn lỗi hình, tiếng, logic nào không? |

## Không cần nhiều AI

Các vai này dùng chung một model được. Điều quan trọng là mỗi vai có cuộc trò chuyện riêng, tài liệu riêng và nhiệm vụ riêng.

Đặc biệt, đừng để vai viết tự soát bài của mình trong cùng cuộc trò chuyện. Mở cuộc mới cho vai soát lỗi và chỉ đưa bản cuối, nó sẽ nhìn như một người xem mới.

## Mẫu giao việc

```text
Bạn là biên tập kịch bản cho video YouTube.
Người xem: [ai]
Video hứa: [điều người xem nhận được]
Việc của bạn: chỉ ra tối đa 5 câu làm chậm câu chuyện, kèm câu thay thế.
Không đổi cốt truyện. Không thêm số liệu mới.

Kịch bản:
[dán vào đây]
```

Mẫu này có đủ bốn phần: vai, bối cảnh, một việc cụ thể, và điều không được làm. Đổi vai thì giữ nguyên khung, chỉ thay phần việc.

## Làm một mình thì bắt đầu từ đâu

Bắt đầu với ba vai: đạo diễn câu chuyện, phụ trách nhân vật, soát lỗi. Quen rồi thêm dần các vai còn lại. Thứ tự làm việc xem ở [Quy trình 9 bước](quy-trinh-lam-video-ai.md).
