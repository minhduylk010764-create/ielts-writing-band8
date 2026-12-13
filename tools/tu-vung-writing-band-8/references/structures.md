# Kho cấu trúc nâng cao cho Task 2 (band 8)

Chọn **3–4 cấu trúc mỗi chu kỳ** mà các từ đích "ngồi vừa" một cách tự nhiên. Mỗi cấu trúc khi đưa vào thẻ `structures` cần có: tên, công thức, chức năng trong Task 2, ví dụ dùng từ đích, và lỗi hay gặp.

Nguyên tắc chọn:
- Cấu trúc phải **phục vụ lập luận**: chỉ quan hệ nguyên nhân–kết quả, nhượng bộ, nhấn mạnh, điều kiện hoặc khái quát hóa. Không chọn cấu trúc chỉ để làm câu trông phức tạp.
- Trong một đoạn văn, cấu trúc đánh dấu như đảo ngữ hay câu chẻ chỉ nên dùng **tối đa một lần**. Phải dạy rõ giới hạn này cho học viên.
- Ưu tiên những cấu trúc học viên band 7 còn dùng sai hoặc chưa dùng: mệnh đề phân từ, danh từ hóa, đảo ngữ điều kiện, cụm nhượng bộ.

| # | Cấu trúc | Công thức | Chức năng trong Task 2 | Hợp với loại từ đích | Lỗi hay gặp |
|---|---|---|---|---|---|
| 1 | Mệnh đề phân từ chỉ kết quả | S + V…, **V-ing** (thereby/thus V-ing)… | Nối nguyên nhân với hệ quả trong một câu gọn | Động từ chỉ nguyên nhân hoặc tác động (*exacerbate, deplete, undermine*) | Sai chủ ngữ ngầm (dangling participle): chủ ngữ của V-ing phải là cả mệnh đề trước hoặc chủ ngữ chính |
| 2 | Mệnh đề phân từ đầu câu | **Having V3 / V-ing / V3**, S + V… | Cho bối cảnh, nguyên nhân hoặc trình tự | Hầu hết động từ | Chủ ngữ của phân từ khác chủ ngữ mệnh đề chính |
| 3 | Danh từ hóa | **The + N + of + O** + V… | Làm câu học thuật hơn, gói một ý thành chủ ngữ | Động từ hoặc tính từ có danh từ đi kèm (*depletion, mitigation, detriment*) | Nhồi quá nhiều danh từ làm câu khó đọc; quên mạo từ hoặc giới từ |
| 4 | Câu chẻ nhấn mạnh | **It is** X **that**… / **What** S V **is**… | Nhấn mạnh nguyên nhân hoặc giải pháp chính | Tính từ đánh giá, cụm danh từ (*pressing, the root cause*) | Lạm dụng; dùng *It is … which* sai chỗ |
| 5 | Đảo ngữ phủ định hoặc giới hạn | **Only when/if**… **will** S V; **Not only** do S V… **but**…; **Rarely/Seldom** do S V | Nhấn mạnh điều kiện cần hoặc tính hai mặt | Động từ giải pháp (*curb, mitigate, incentivise*) | Quên đảo trợ động từ; dùng nhiều hơn một lần trong bài |
| 6 | Đảo ngữ điều kiện | **Should** S V…, S will…; **Were** S to V…, S would… | Giả định về chính sách hoặc giải pháp, giọng trang trọng | Động từ hành động của chính phủ hoặc cá nhân | Dùng *Should* kèm *if*; sai dạng động từ |
| 7 | Cụm nhượng bộ | **While/Although** S V…, …; **Much as** S V…; **However** + adj + S + be… | Thừa nhận quan điểm đối lập trước khi phản bác | Tính từ hoặc trạng từ đánh giá | *Although… but…*; *Despite* + mệnh đề |
| 8 | Bị động tường thuật | **It is widely argued/acknowledged that**…; S **is thought to** V… | Khái quát hóa và hedging, tránh giọng "I think" | Mọi mục; hợp với giọng mở bài và khái quát | Dùng *It is argued* rồi lại thêm *by people* |
| 9 | So sánh kép | **The** + comparative…, **the** + comparative… | Quan hệ tỉ lệ thuận hoặc nghịch | Trạng từ hoặc tính từ chỉ mức độ (*disproportionately, more severe*) | Thiếu *the*; đảo sai trật tự |
| 10 | Mệnh đề quan hệ rút gọn hoặc đồng vị ngữ | N, **a + N phrase**, …; N **V-ing/V3** … | Thêm thông tin mà không cần câu mới | Cụm danh từ (*a pressing concern*) | Thiếu dấu phẩy; mạo từ |
| 11 | Hedging bằng modal | S **may well / is likely to / could arguably** V | Lập luận thận trọng, tránh khẳng định tuyệt đối (band 8 cần "precise meanings") | Động từ kết quả | Dồn hedging nhiều lớp (*may possibly perhaps*) |
| 12 | Cấu trúc mục đích hoặc phương tiện | **By V-ing**, S can…; S V… **so as to / in order to** V | Diễn đạt giải pháp và cơ chế | Động từ giải pháp (*incentivise, curb*) | Chủ ngữ của *By V-ing* không khớp với chủ ngữ chính |

## Cách dạy cấu trúc trong blueprint
- **Buổi 3, phần `structures`**: thẻ cấu trúc ngắn gọn. Mỗi thẻ có 1 ví dụ chứa từ đích và 1 lỗi hay gặp.
- **Buổi 3, phần ghép câu (`rewrite`)**: đưa 2 câu đơn, yêu cầu ghép bằng cấu trúc X và dùng từ Y. `must_use` gồm regex của từ đích **và** dấu hiệu cấu trúc nếu bắt được bằng regex (ví dụ `^Only (when|if)`, `,\s*\w+ing\b`).
- **Buổi 4, bài viết**: checklist yêu cầu ít nhất 2 cấu trúc khác nhau trong số các cấu trúc đã học, dùng tự nhiên.
