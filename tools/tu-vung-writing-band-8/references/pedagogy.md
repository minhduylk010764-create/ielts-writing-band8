# Cơ sở sư phạm của bộ quy tắc

Mỗi nguyên tắc dưới đây đi kèm **hệ quả thiết kế** đã được đưa vào blueprint. Khi phải tự quyết một điều SKILL.md chưa nói rõ, quay về các nguyên tắc này.

## 1. "Biết một từ" gồm hình thức, nghĩa và cách dùng — ở cả hai chiều tiếp nhận và sản xuất
Khung của Paul Nation (*Learning Vocabulary in Another Language*, 2001/2013) chia kiến thức từ thành ba mảng: **form** (chính tả, phát âm, cấu tạo từ), **meaning** (hình thức–nghĩa, khái niệm, liên tưởng) và **use** (chức năng ngữ pháp, collocation, giới hạn sử dụng như register và tần suất). Mỗi mảng đều có chiều tiếp nhận và chiều sản xuất.
- Học viên band 7 thường đã có *meaning* ở chiều tiếp nhận. Thứ còn thiếu là **use** ở chiều sản xuất: collocation, khung ngữ pháp, register.
- **Thiết kế:** nghĩa chỉ được kiểm tra ở Buổi 1. Từ Buổi 2 trở đi, mọi bài tập đều nhắm vào *use*, và tỉ lệ bài sản xuất tăng dần.

## 2. Truy xuất tốt hơn đọc lại (retrieval practice / testing effect)
Roediger & Karpicke (2006) và Karpicke & Roediger (2008, *Science*, thí nghiệm học cặp từ Swahili–Anh) cho thấy việc **lặp lại truy xuất** quyết định độ nhớ dài hạn, còn đọc lại thêm hầu như không cộng thêm gì.
- **Thiết kế:** phần lớn thời gian của mỗi buổi là truy xuất. Thẻ từ chỉ xuất hiện ở Buổi 1. Mỗi mục được truy xuất ≥ 3 lần mỗi buổi.

## 3. Truy xuất sản xuất cho kiến thức sản xuất
Webb (2005, 2009) chỉ ra rằng học kiểu tiếp nhận chủ yếu tạo ra kiến thức tiếp nhận, còn học kiểu sản xuất (tự gõ hoặc viết ra từ) tạo ra kiến thức sản xuất tốt hơn. Đây chính là thứ cần cho Writing.
- **Thiết kế:** dạng gợi ý giảm dần qua các buổi. Buổi 1 có chữ cái đầu. Buổi 2 chỉ có định nghĩa hoặc nghĩa tiếng Việt. Buổi 3–4 chỉ có ngữ cảnh hoặc ý tưởng. Nhận ra từ không có nghĩa là dùng được từ.

## 4. Giãn cách (spacing effect)
Phân tích tổng hợp của Cepeda và cộng sự (2006) và nghiên cứu "temporal ridgeline" (Cepeda và cộng sự, 2008) cho thấy học giãn cách hơn hẳn học dồn, và khoảng cách tối ưu tăng theo thời gian cần nhớ. Nghiên cứu về từ vựng L2 (Nakata và các tác giả khác) cũng ủng hộ giãn cách. Bằng chứng về giãn cách tăng dần so với giãn cách đều thì chưa ngã ngũ. Điều chắc chắn là **phải có khoảng cách và phải có truy xuất trong mỗi lần ôn**.
- **Thiết kế:** các ngày 1, 2, 4, 8 (khoảng cách +1, +2, +4). Mỗi buổi đủ xa buổi trước để việc truy xuất có độ khó vừa phải nhưng chưa quên hẳn.

## 5. Số lần gặp
Webb (2007) và phân tích tổng hợp của Uchihara, Webb & Yanagisawa (2019, *Language Learning*) cho thấy số lần gặp từ có tác động rõ nhưng không tuyến tính. Khoảng 10 lần gặp trở lên mới cho kiến thức tương đối đầy đủ ở nhiều khía cạnh của từ.
- **Thiết kế:** mỗi mục được gặp ≥ 12 lần qua chu kỳ, phân bổ qua các loại xử lý khác nhau. `build.py` đếm và báo lỗi nếu thiếu.

## 6. Mức độ tham gia (Involvement Load) và phân tích đặc điểm kỹ thuật (TFA)
Theo Laufer & Hulstijn (2001), từ được nhớ tốt hơn khi bài tập tạo ra **need** (cần dùng từ để hoàn thành bài), **search** (phải tự tìm từ hoặc nghĩa) và **evaluation** (phải so sánh, cân nhắc từ có hợp ngữ cảnh không). Bài viết có dùng từ đích tạo mức tham gia cao nhất. Technique Feature Analysis của Nation & Webb (2011) bổ sung các yếu tố khác: truy xuất, sử dụng sáng tạo (generative use), chú ý, lặp lại.
- **Thiết kế:** mọi phần đều có ít nhất một yếu tố *evaluation*: chọn collocation, phân biệt từ gần nghĩa, đánh giá câu tự nhiên hay không. Buổi 3–4 đạt mức tham gia tối đa nhờ dịch, viết lại và viết đoạn.

## 7. TOPRA: đừng bắt xử lý nghĩa quá sâu khi vừa gặp hình thức mới
Mô hình TOPRA của Barcroft (2002, 2004) cho thấy viết câu với từ vừa mới gặp lần đầu có thể làm **giảm** khả năng nhớ hình thức từ. Lý do là nguồn lực xử lý bị kéo sang nghĩa và ngữ pháp, nên hình thức từ bị xao nhãng.
- **Thiết kế:** Buổi 1 không bắt viết câu tự do. Buổi 1 tập trung gắn hình thức với nghĩa và truy xuất hình thức (điền từ có gợi ý chữ cái). Việc viết câu và viết đoạn để sang Buổi 2–4, khi hình thức đã vững.

## 8. Collocation là điểm nghẽn, nhất là collocation không tương ứng với L1
Nesselhauf (2003) và Wolter & Gyllstad (2011) cho thấy collocation không có tương ứng trong L1 (L1-incongruent) khó học và hay sai hơn. Boers & Lindstromberg (2009) ủng hộ việc dạy rõ ràng các cụm từ, có chú ý đến hình thức.
- **Thiết kế:** mỗi thẻ từ có một bẫy cho người Việt, kèm câu sai và câu sửa. Phương án nhiễu trong bài collocation lấy từ các lỗi dịch thẳng kiểu tiếng Việt. Lời giải thích phải so sánh trực tiếp với cách nói tiếng Việt khi cần.

## 9. Chú ý (noticing) và output bị đẩy (pushed output)
Giả thuyết Noticing (Schmidt, 1990): người học phải chú ý đến hình thức thì mới hấp thụ được. Giả thuyết Output (Swain, 1985, 1995): khi phải tự nói hoặc viết, người học nhận ra lỗ hổng giữa điều muốn diễn đạt và điều diễn đạt được.
- **Thiết kế:** Buổi 1 mở đầu bằng một **pretest**: học viên tự viết một ý bằng vốn hiện có, rồi so với câu band 8. Khoảng cách giữa hai câu giúp học viên nhận ra từ đích (Richland, Kornell & Kao, 2009, về hiệu ứng pretest; Slamecka & Graf, 1978, về hiệu ứng tự tạo). Đoạn mẫu có tô sáng từ đích.

## 10. Độ khó đáng có và học xen kẽ
Bjork (1994) cho rằng những khó khăn "đáng có" như truy xuất, giãn cách, xen kẽ tuy làm việc học chậm hơn nhưng giúp nhớ lâu và chuyển giao tốt hơn. Kornell & Bjork (2008) cho thấy học xen kẽ cải thiện khả năng phân biệt.
- **Thiết kế:** từ Buổi 2, thứ tự các mục luôn bị trộn. Buổi 3–4 trộn các mục với nhau và với chu kỳ trước. Bài phân biệt từ gần nghĩa đặt các mục dễ nhầm cạnh nhau.

## 11. Phản hồi sửa lỗi ngay lập tức
Truy xuất không có phản hồi dễ làm học viên "nhớ luôn" đáp án sai. Phản hồi ngay kèm giải thích giúp sửa lỗi và tăng giá trị của truy xuất.
- **Thiết kế:** template chấm và giải thích ngay sau từng câu. Với các phần viết, học viên tự kiểm tra từ đích bằng regex, so với bài mẫu và tự đánh giá, rồi gửi giáo viên chấm.

## 12. Sử dụng sáng tạo và chuyển giao
Joe (1998) và Nation & Webb (2011): khi dùng từ trong ngữ cảnh **mới, khác với ngữ cảnh đã gặp** (generative use), học viên nhớ tốt hơn và dùng linh hoạt hơn. Đây đúng là chữ "flexibly" trong band descriptor band 8.
- **Thiết kế:** Buổi 4 có phần chuyển giao, dùng từ đích ở chủ đề Task 2 khác. Mỗi buổi đều dùng ngữ cảnh mới.

## 13. Lưu loát và tự động hóa
Nhánh fluency trong bốn nhánh học của Nation, cùng lý thuyết luyện kỹ năng (DeKeyser): kiến thức chỉ dùng được trong phòng thi khi được truy xuất nhanh, dưới áp lực thời gian.
- **Thiết kế:** Buổi 4 có truy xuất tốc độ và viết đoạn thân bài có bấm giờ, gần với điều kiện thi thật.

## 14. Tải nhận thức
Quá nhiều mục mới trong một lần học làm loãng sự chú ý và số lần truy xuất cho mỗi mục.
- **Thiết kế:** 8–12 mục cho mỗi chu kỳ 30 phút. Danh sách dài hơn thì chia thành nhiều chu kỳ, các chu kỳ gối lên nhau và có phần ôn xen kẽ.

## 15. Siêu nhận thức: tự đánh giá có giới hạn
Người học thường đánh giá quá cao mức nhớ của mình ngay sau khi học. Tự đánh giá có ích để học viên ý thức về điểm yếu và để giáo viên biết mục nào cần ôn, nhưng **không** dùng nó để bỏ bớt mục khỏi buổi sau.
- **Thiết kế:** cuối mỗi buổi có phần tự đánh giá 3 mức cho từng mục, đưa vào báo cáo gửi thầy. Buổi sau vẫn truy xuất đủ mọi mục.

## 16. Đặc thù band 8: chính xác và tự nhiên quan trọng hơn hiếm
Band descriptors (bản 2023) mô tả band 8 LR là dùng nguồn từ rộng một cách linh hoạt để diễn đạt nghĩa chính xác, dùng khéo từ ít phổ biến khi phù hợp, và chỉ thỉnh thoảng sai chọn từ hoặc collocation. Việc dùng từ "kêu" mà sai sắc thái hoặc collocation sẽ kéo điểm xuống.
- **Thiết kế:** Buổi 2 có bài đánh giá câu tự nhiên hay không. Buổi 3 có bài chọn giữa phiên bản nhồi từ và phiên bản tự nhiên. Bài viết ở Buổi 4 yêu cầu dùng từ "tự nhiên, không ép", với checklist tự soát mật độ từ đích.
