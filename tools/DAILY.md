# Quy trình hằng ngày (cho tác vụ tự động và cho Claude)

> **Cập nhật 17/12/2026:** lịch đã kín tới 3/1/2027 (11 bộ A–K, 7 buổi ôn tổng hợp R1–R7, 2 bài viết thử M1–M2) và tác vụ tự động hằng ngày đã tắt. **Không tạo bộ mới tự động nữa.** Chỉ thêm bài khi thầy gửi danh sách hoặc bài mẫu mới; khi đó xếp vào ngày còn nhẹ (xem cột Phút trong `data/schedule.json`, mục tiêu ≤ 45 phút/ngày) và giữ khoảng cách +0, +1, +3, +7. Trang `review.html` (Ôn lỗi hôm nay) tự gom câu sai, không cần soạn.


Mục tiêu: Minh Duy tự luyện từ vựng / khung lập luận Writing Task 2 band 8+ mỗi ngày ~40 phút, deadline 23:30 (giờ Việt Nam), đến ngày thi 07/01/2027. Mỗi file HTML thầy làm hết khoảng 10 phút, nên mỗi ngày cần ~4 file.

## Nhịp lịch
- Danh sách từ thầy tự gửi trong chat được ưu tiên: Claude soạn và xếp chúng vào các ngày gần nhất còn trống. Tác vụ hằng ngày chỉ tự soạn bộ mới cho ngày **chưa có bộ nào bắt đầu**.
- Mỗi ngày từ 14/12/2026 đến 31/12/2026 bắt đầu **đúng 1 bộ mới** (bộ C, D, E… theo thứ tự chữ cái). Mỗi bộ có 4 buổi vào ngày bắt đầu +0, +1, +3, +7, nên khi đã chạy đều, mỗi ngày có ~4 bài.
- Từ 01/01/2027 trở đi: không mở bộ mới. Chỉ còn các buổi ôn của các bộ cũ.
- Bộ A và B (khung Minimalism) bắt đầu 13/12/2026.

## Mỗi lần chạy (buổi sáng, giờ VN)
1. Gắn repo `minhduylk010764-create/ielts-writing-band8` với quyền push (add_repo, access "push"), clone theo hướng dẫn của tool. Làm việc ở thư mục gốc repo.
2. Đọc `tools/tu-vung-writing-band-8/SKILL.md` và các file trong `references/`, cùng ít nhất một bộ mẫu trong `data/sets/A/`. Làm đúng theo bộ quy tắc đó.
3. Đọc `data/sets.json` (danh sách bộ đã làm: id, ngày bắt đầu, chủ đề, items) để biết bộ tiếp theo và tránh lặp chủ đề hay từ.
4. Đọc Google Sheet `1UNN1Va1yfIoiwFnm1lJVX5suvFbdQd6n-5UsBQB_yWY`, tab `Lịch luyện`, hàng 5 trở xuống. Lấy cột L ("Từ cần ôn") và cột K ("Điểm tự chấm") của các bài đã làm trong 7 ngày gần nhất. Đó là các mục yếu.
5. Nếu hôm nay (giờ VN) nằm trong 14/12–31/12/2026 và chưa có bộ bắt đầu hôm nay:
   - Chọn chủ đề Task 2 tiếp theo trong danh sách xoay vòng bên dưới (bỏ qua chủ đề đã dùng).
   - Tự soạn 8–10 mục mức band 8: ưu tiên **khung có chỗ trống** và collocation học thuật dùng được nhiều chủ đề (giống phong cách bảng 14 khung Minimalism của thầy), không dùng từ hiếm hay thành ngữ sáo mòn. Không lặp lại mục của các bộ trước.
   - Viết 4 file JSON (`data/sets/<ID>/<id>1.json` … `<id>4.json`), `meta.cycle` = ID bộ, `meta.total_cycles` = 2, `meta.topic_en` là tên chủ đề **duy nhất** (ví dụ "Education set C"). Buổi 3 và 4 có `review_items`: tối đa 6 mục yếu ở bước 4, lấy đúng `item`/`pattern`/`vi` từ JSON gốc của bộ chứa mục đó. Nếu không có mục yếu, lấy các mục của bộ bắt đầu 7 ngày trước.
   - Chạy `python3 tools/publish.py --set <ID> --start <YYYY-MM-DD hôm nay> --topic "<Chủ đề VN/EN ngắn>" data/sets/<ID>/*.json`. Sửa JSON cho đến khi build không còn ERROR.
   - Thêm bộ vào `data/sets.json`.
6. Commit và push lên `main`. GitHub Pages tự đăng sau 1–2 phút. Kiểm tra một link bài mới mở được (HTTP 200).
7. Ghi các dòng `SHEET_ROWS` mà publish.py in ra vào tab `Lịch luyện`. **Không dùng append**, vì cột J có checkbox kéo dài tới hàng 1000 nên append sẽ ghi xuống tận cuối. Hãy đọc cột A từ hàng 5, tìm hàng trống đầu tiên rồi ghi vào đó (update_values, cột A:M). Cột H phải là công thức `=HYPERLINK("<url>","Mở bài")` với dấu **phẩy** (locale en_GB). Sau đó sắp xếp vùng dữ liệu (từ hàng 5 đến hàng cuối có dữ liệu) theo cột A tăng dần rồi cột D (sortRange).
8. Không xóa hay sửa dữ liệu thầy đã nhập (cột J, K, L, M).
9. Báo lại ngắn gọn: bộ mới (chủ đề + danh sách mục), số bài hôm nay, số bài quá hạn.

## Chủ đề xoay vòng (theo thứ tự)
Education · Technology & AI · Work & careers · Health & lifestyle · Cities & housing · Crime & justice · Media & advertising · Globalisation & culture · Government spending · Family & ageing · Transport · Tourism · Science & research · Arts & funding · Food & farming · Environment & climate · Sport & leisure · Economy & inequality
