# Học cùng · Toán: kỹ năng và câu hỏi mẫu để thầy cô xem lại

Tạo tự động ngày 20/12/2026 từ mã nguồn (hoccung-backend, `review_export`). 117 kỹ năng, lớp 1–12, 2 câu mẫu cho mỗi độ khó. Đừng sửa file này trực tiếp: góp ý vào file CSV đi kèm.

## Thầy cô xem giúp

1. Tên kỹ năng, lớp, học kì và thứ tự có đúng chương trình GDPT 2018 không? Thiếu kỹ năng quan trọng nào?
   (Học cùng chỉ ra bài của học kì 2 từ giữa tháng 1, khi trường đã dạy tới.)
2. Kỹ năng nền (điều kiện trước) có hợp lý không?
3. Câu hỏi mẫu: đề có rõ, đúng thuật ngữ sách giáo khoa, số liệu có thực tế không? Đáp án có đúng không?
4. Độ khó 1–2–3 có tăng dần hợp lý không?
5. «Vững sau ít nhất N câu»: học sinh được coi là vững một kỹ năng khi làm đúng từ 80% số câu gần
   nhất (lần làm đầu tiên của mỗi câu), và đã làm ít nhất N câu. N hiện theo lớp (lớp 1–3: 5,
   lớp 4–5: 6, lớp 6–9: 8, lớp 10–12: 10). Kỹ năng nào cần nhiều hoặc ít câu hơn, thầy cô ghi
   số câu vào cột Góp ý.

Ghi nhận xét vào file **math.csv** (cột «Nhận xét: Đạt / Sửa / Bỏ» và «Góp ý»), mở bằng Excel hoặc Google Sheets.

## Cách Học cùng dùng các câu hỏi này

- **Sinh câu hỏi:** mỗi kỹ năng có một bộ sinh câu hỏi. Số liệu được chọn ngẫu nhiên trong khoảng hợp lý
  của lớp đó; đáp án do máy tính (SymPy) tính từ chính số liệu của câu, không do AI viết. Câu nào đáp án
  không tự kiểm tra được thì không bao giờ được đưa ra.
- **Độ khó:** 1 = làm quen (áp dụng thẳng), 2 = cơ bản (thường có đổi đơn vị hoặc thêm một bước),
  3 = nâng cao (làm ngược công thức hoặc hai bước). Học cùng chọn độ khó theo mức nắm vững của học sinh.
- **Luyện tập:** sai 3 lần thì hiện đáp án. **Bài tập về nhà:** không hiện đáp án cho đến khi làm đúng;
  «Hỏi Học cùng» chỉ gợi ý từng bước.
- **Bài tập về nhà tự trộn:** 60% kỹ năng còn yếu (kèm kỹ năng nền nếu nền cũng yếu),
  30% bài đang học, 10% ôn lại theo lịch lặp lại ngắt quãng. Khi phụ huynh chọn một
  kỹ năng: 70% kỹ năng đó, 20% chỗ yếu, 10% ôn lại.

## Lớp 1

### Các số từ 0 đến 10 (đếm, đọc, viết, số liền trước, liền sau)

Mã `m1.numbers_10` · Học kì 1 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | 🚗 🚗 🚗 🚗 🚗  Có bao nhiêu ô tô? | 5 |  |
| 1 · làm quen | Điền số còn thiếu vào dãy số: 6, □, 8, 9, 10 | 7 |  |
| 2 · cơ bản | ⭐ ⭐ ⭐ ⭐  Có bao nhiêu ngôi sao? | 4 |  |
| 2 · cơ bản | Số liền sau của số 7 là số nào? | 8 |  |
| 3 · nâng cao | Trong các số 3, 9, 1, 5, số nào bé nhất? | 1 |  |
| 3 · nâng cao | Trong các số 2, 3, 6, 7, số nào lớn nhất? | 7 |  |

### Nhiều hơn, ít hơn, bằng nhau. So sánh số trong phạm vi 10

Mã `m1.compare_10` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Các số từ 0 đến 10 (đếm, đọc, viết, số liền trước, liền sau)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Chọn dấu thích hợp: $3 \;\square\; 5$ A. <  B. >  C. = | < |  |
| 1 · làm quen | Chọn dấu thích hợp: $2 \;\square\; 10$ A. <  B. >  C. = | < |  |
| 2 · cơ bản | Hàng trên: 🍎 🍎 🍎 🍎 🍎 🍎 🍎  Hàng dưới: 🍎  Số quả táo ở hàng trên so với hàng dưới thế nào? A. Nhiều hơn  B. Ít hơn  C. Bằng nhau | Nhiều hơn |  |
| 2 · cơ bản | Xếp các số 3, 1, 4 theo thứ tự từ bé đến lớn. Số đứng ở vị trí thứ 1 là số nào? | 1 |  |
| 3 · nâng cao | Chọn dấu thích hợp: $9 \;\square\; 3$ A. <  B. >  C. = | > |  |
| 3 · nâng cao | Chọn dấu thích hợp: $8 \;\square\; 8$ A. <  B. >  C. = | = |  |

### Mấy và mấy (tách, gộp số)

Mã `m1.split_10` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Các số từ 0 đến 10 (đếm, đọc, viết, số liền trước, liền sau)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Có 3 ô tô, trong đó 1 ô tô ở trong hộp. Có bao nhiêu ô tô ở ngoài hộp?  🚗 🚗 🚗 | 2 |  |
| 1 · làm quen | 2 gồm 1 và mấy? | 1 |  |
| 2 · cơ bản | Có 8 ô tô, trong đó 6 ô tô ở trong hộp. Có bao nhiêu ô tô ở ngoài hộp?  🚗 🚗 🚗 🚗 🚗 🚗 🚗 🚗 | 2 |  |
| 2 · cơ bản | 7 gồm 5 và mấy? | 2 |  |
| 3 · nâng cao | 6 gồm 2 và mấy? | 4 |  |
| 3 · nâng cao | Gộp 3 và 1 được mấy? | 4 |  |

### Hình vuông, hình tròn, hình tam giác, hình chữ nhật

Mã `m1.shapes_2d` · Học kì 1 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Trong hình bên có bao nhiêu hình chữ nhật? | 2 |  |
| 1 · làm quen | Trong hình bên có bao nhiêu hình vuông? | 3 |  |
| 2 · cơ bản | Trong hình bên có bao nhiêu hình tam giác? | 2 |  |
| 2 · cơ bản | Hình tam giác có mấy đỉnh (góc)? | 3 |  |
| 3 · nâng cao | Mặt đồng hồ treo tường thường có dạng hình gì? A. Hình tam giác  B. Hình tròn  C. Hình vuông  D. Hình chữ nhật | Hình tròn |  |
| 3 · nâng cao | Hình tam giác có mấy cạnh? | 3 |  |

### Cộng, trừ trong phạm vi 10

Mã `m1.add_sub_10` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Mấy và mấy (tách, gộp số)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $1 - 1$ | 0 |  |
| 1 · làm quen | Tính: $4 - 2$ | 2 |  |
| 2 · cơ bản | Tính: $6 - 6$ | 0 |  |
| 2 · cơ bản | Tính: $7 + 1$ | 8 |  |
| 3 · nâng cao | Tính: $9 + 0$ | 9 |  |
| 3 · nâng cao | Tính: $10 - 9$ | 1 |  |

### Khối lập phương, khối hộp chữ nhật. Vị trí, định hướng

Mã `m1.solids_position` · Học kì 1 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Đồ vật «con xúc xắc» có dạng khối gì? A. Khối lập phương  B. Khối hộp chữ nhật | Khối lập phương |  |
| 1 · làm quen | Lan ở bên phải Tú. Vậy Tú ở … Lan? A. bên phải  B. bên trái | bên trái |  |
| 2 · cơ bản | Bình ở phía trước Minh. Vậy Minh ở … Bình? A. phía sau  B. phía trước | phía sau |  |
| 2 · cơ bản | Hoa ở phía sau Lan. Vậy Lan ở … Hoa? A. phía sau  B. phía trước | phía trước |  |
| 3 · nâng cao | Hoa ở phía dưới Mai. Vậy Mai ở … Hoa? A. phía dưới  B. phía trên | phía trên |  |
| 3 · nâng cao | Đồ vật «hộp bánh» có dạng khối gì? A. Khối lập phương  B. Khối hộp chữ nhật | Khối hộp chữ nhật |  |

### Số có hai chữ số (chục, đơn vị; đọc, viết số)

Mã `m1.numbers_100` · Học kì 2 · Vững sau ít nhất 5 câu · Cần trước: Các số từ 0 đến 10 (đếm, đọc, viết, số liền trước, liền sau)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Số liền trước của 26 là số nào? | 25 |  |
| 1 · làm quen | Số liền sau của 70 là số nào? | 71 |  |
| 2 · cơ bản | Số liền sau của 46 là số nào? | 47 |  |
| 2 · cơ bản | Số gồm 9 chục và 7 đơn vị là số nào? | 97 |  |
| 3 · nâng cao | Số 53 gồm mấy chục? | 5 |  |
| 3 · nâng cao | Số «mười một» viết là số nào? | 11 |  |

### So sánh các số trong phạm vi 100

Mã `m1.compare_100` · Học kì 2 · Vững sau ít nhất 5 câu · Cần trước: Số có hai chữ số (chục, đơn vị; đọc, viết số)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Chọn dấu thích hợp: $7 \;\square\; 18$ A. <  B. >  C. = | < |  |
| 1 · làm quen | Chọn dấu thích hợp: $12 \;\square\; 9$ A. <  B. >  C. = | > |  |
| 2 · cơ bản | Chọn dấu thích hợp: $9 \;\square\; 81$ A. <  B. >  C. = | < |  |
| 2 · cơ bản | Chọn dấu thích hợp: $64 \;\square\; 90$ A. <  B. >  C. = | < |  |
| 3 · nâng cao | Chọn dấu thích hợp: $84 \;\square\; 89$ A. <  B. >  C. = | < |  |
| 3 · nâng cao | Chọn dấu thích hợp: $80 \;\square\; 80$ A. <  B. >  C. = | = |  |

### Dài hơn, ngắn hơn. Xăng-ti-mét

Mã `m1.length_cm` · Học kì 2 · Vững sau ít nhất 5 câu · Cần trước: Cộng, trừ trong phạm vi 10

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Cái bút chì dài 18 cm, cái thước kẻ dài 4 cm. Vật nào dài hơn? A. Cái bút chì  B. Cái thước kẻ | Cái bút chì |  |
| 1 · làm quen | Đoạn thẳng AB dài 5 cm, đoạn thẳng CD dài 3 cm. AB dài hơn CD bao nhiêu xăng-ti-mét? | 2 |  |
| 2 · cơ bản | Cái bút chì dài 16 cm, cái thước kẻ dài 13 cm. Vật nào dài hơn? A. Cái bút chì  B. Cái thước kẻ | Cái bút chì |  |
| 2 · cơ bản | Đoạn thẳng AB dài 19 cm, đoạn thẳng CD dài 15 cm. AB dài hơn CD bao nhiêu xăng-ti-mét? | 4 |  |
| 3 · nâng cao | Đoạn thẳng AB dài 10 cm, đoạn thẳng CD dài 9 cm. AB dài hơn CD bao nhiêu xăng-ti-mét? | 1 |  |
| 3 · nâng cao | Nối hai đoạn thẳng dài 4 cm và 16 cm thành một đoạn thẳng. Đoạn thẳng mới dài bao nhiêu xăng-ti-mét? | 20 |  |

### Cộng, trừ không nhớ trong phạm vi 100

Mã `m1.add_sub_100_no_carry` · Học kì 2 · Vững sau ít nhất 5 câu · Cần trước: Cộng, trừ trong phạm vi 10, Số có hai chữ số (chục, đơn vị; đọc, viết số)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $40 + 30$ | 70 |  |
| 1 · làm quen | Tính: $10 + 50$ | 60 |  |
| 2 · cơ bản | Tính: $50 + 37$ | 87 |  |
| 2 · cơ bản | Tính: $58 - 1$ | 57 |  |
| 3 · nâng cao | Tính: $51 - 51$ | 0 |  |
| 3 · nâng cao | Tính: $79 - 74$ | 5 |  |

### Xem giờ đúng. Các ngày trong tuần

Mã `m1.clock_days` · Học kì 2 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Đồng hồ trong hình chỉ mấy giờ? | 9 |  |
| 1 · làm quen | Hôm nay là Thứ Sáu. Hôm qua là thứ mấy? A. Thứ Tư  B. Thứ Sáu  C. Thứ Năm  D. Thứ Bảy | Thứ Năm |  |
| 2 · cơ bản | Hôm nay là Thứ Ba. Hôm qua là thứ mấy? A. Thứ Tư  B. Thứ Ba  C. Thứ Hai  D. Chủ nhật | Thứ Hai |  |
| 2 · cơ bản | Đồng hồ trong hình chỉ mấy giờ? | 4 |  |
| 3 · nâng cao | Hôm nay là Thứ Tư. Ngày mai là thứ mấy? A. Thứ Ba  B. Thứ Tư  C. Thứ Sáu  D. Thứ Năm | Thứ Năm |  |
| 3 · nâng cao | Hôm nay là Chủ nhật. Ngày mai là thứ mấy? A. Thứ Ba  B. Thứ Bảy  C. Chủ nhật  D. Thứ Hai | Thứ Hai |  |

## Lớp 2

### Ôn tập các số đến 100. Tia số, số liền trước, số liền sau

Mã `m2.review_100` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: So sánh các số trong phạm vi 100

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Số liền trước của 83 là số nào? | 82 |  |
| 1 · làm quen | Số liền trước của 18 là số nào? | 17 |  |
| 2 · cơ bản | Trên tia số, các số cách đều nhau. Điền số còn thiếu: 16, 26, □, 46, 56 | 36 |  |
| 2 · cơ bản | Chọn dấu thích hợp: $35 \;\square\; 32$ A. <  B. >  C. = | > |  |
| 3 · nâng cao | Chọn dấu thích hợp: $47 \;\square\; 45$ A. <  B. >  C. = | > |  |
| 3 · nâng cao | Trên tia số, các số cách đều nhau. Điền số còn thiếu: 95, 96, 97, □, 99 | 98 |  |

### Số hạng, tổng, số bị trừ, số trừ, hiệu. Hơn, kém nhau bao nhiêu

Mã `m2.terms_add_sub` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Cộng, trừ không nhớ trong phạm vi 100

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Hai số 23 và 9 hơn kém nhau bao nhiêu đơn vị? | 14 |  |
| 1 · làm quen | Tổng của 21 và 20 là bao nhiêu? | 41 |  |
| 2 · cơ bản | Tổng của 41 và 39 là bao nhiêu? | 80 |  |
| 2 · cơ bản | Hà có 23 quyển truyện, Tú có 20 quyển truyện. Hà có nhiều hơn Tú bao nhiêu quyển truyện? | 3 |  |
| 3 · nâng cao | Minh có 26 nhãn vở, Bình có 21 nhãn vở. Minh có nhiều hơn Bình bao nhiêu nhãn vở? | 5 |  |
| 3 · nâng cao | Hai số 32 và 27 hơn kém nhau bao nhiêu đơn vị? | 5 |  |

### Phép cộng, phép trừ (qua 10) trong phạm vi 20

Mã `m2.add_sub_20_carry` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Cộng, trừ trong phạm vi 10

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $6 + 9$ | 15 |  |
| 1 · làm quen | Tính: $6 + 7$ | 13 |  |
| 2 · cơ bản | Điền số thích hợp vào ô trống: $6 + \square = 15$ | 9 |  |
| 2 · cơ bản | Tính: $3 + 9$ | 12 |  |
| 3 · nâng cao | Tính: $13 - 5$ | 8 |  |
| 3 · nâng cao | Tính: $8 + 5$ | 13 |  |

### Bài toán về thêm, bớt; nhiều hơn, ít hơn

Mã `m2.more_less` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Phép cộng, phép trừ (qua 10) trong phạm vi 20

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Minh có 12 quả táo. Nam có nhiều hơn Minh 5 quả táo. Hỏi Nam có bao nhiêu quả táo? | 17 |  |
| 1 · làm quen | Bình có 14 cái kẹo. Minh có ít hơn Bình 8 cái. Hỏi Minh có bao nhiêu cái kẹo? | 6 |  |
| 2 · cơ bản | Minh có 44 viên bi. Bình có ít hơn Minh 17 viên. Hỏi Bình có bao nhiêu viên bi? | 27 |  |
| 2 · cơ bản | Linh có 56 viên bi. Hoa có ít hơn Linh 12 viên. Hỏi Hoa có bao nhiêu viên bi? | 44 |  |
| 3 · nâng cao | Hoa có 39 bông hoa. Linh có ít hơn Hoa 21 bông. Hỏi Linh có bao nhiêu bông hoa? | 18 |  |
| 3 · nâng cao | Linh có 16 bông hoa. Minh có ít hơn Linh 6 bông. Hỏi Minh có bao nhiêu bông hoa? | 10 |  |

### Ki-lô-gam, lít

Mã `m2.kg_litre` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Phép cộng, phép trừ (qua 10) trong phạm vi 20

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $13\,\text{kg} + 8\,\text{kg} = \square\,\text{kg}$ | 21 |  |
| 1 · làm quen | Tính: $14\,\text{l} + 2\,\text{l} = \square\,\text{l}$ | 16 |  |
| 2 · cơ bản | Nhà Lan có 9 ki-lô-gam đường, đã dùng hết 4 ki-lô-gam. Hỏi nhà Lan còn lại bao nhiêu ki-lô-gam đường? | 5 |  |
| 2 · cơ bản | Nhà Lan có 9 lít sữa, đã dùng hết 2 lít. Hỏi nhà Lan còn lại bao nhiêu lít sữa? | 7 |  |
| 3 · nâng cao | Nhà Lan có 16 lít nước mắm, đã dùng hết 6 lít. Hỏi nhà Lan còn lại bao nhiêu lít nước mắm? | 10 |  |
| 3 · nâng cao | Nhà Lan có 23 lít sữa, đã dùng hết 13 lít. Hỏi nhà Lan còn lại bao nhiêu lít sữa? | 10 |  |

### Cộng, trừ có nhớ trong phạm vi 100

Mã `m2.add_sub_100_carry` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Cộng, trừ không nhớ trong phạm vi 100, Phép cộng, phép trừ (qua 10) trong phạm vi 20

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $59 + 6$ | 65 |  |
| 1 · làm quen | Tính: $82 + 9$ | 91 |  |
| 2 · cơ bản | Tính: $28 + 59$ | 87 |  |
| 2 · cơ bản | Tính: $64 - 18$ | 46 |  |
| 3 · nâng cao | Tính: $80 - 39$ | 41 |  |
| 3 · nâng cao | Tính: $51 - 43$ | 8 |  |

### Điểm, đoạn thẳng. Hình tứ giác. Đếm hình

Mã `m2.count_shapes` · Học kì 1 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Hình bên có bao nhiêu hình tam giác? | 2 | Có 2 hình tam giác: ABC, ACD. |
| 1 · làm quen | Hình bên có bao nhiêu hình tam giác? | 3 | Có 3 hình tam giác: ABC, ABD, ACD. |
| 2 · cơ bản | Hình bên có bao nhiêu hình tam giác? | 6 | Có 6 hình tam giác: ABC, ABD, ABE, ACD, ACE, ADE. |
| 2 · cơ bản | Hình bên có bao nhiêu hình tứ giác? | 6 | Có 6 hình tứ giác: ABCD, ADHE, ADIF, BCHE, BCIF, EFIH. |
| 3 · nâng cao | Hình bên có bao nhiêu hình tam giác? | 2 | Có 2 hình tam giác: ABC, ACD. |
| 3 · nâng cao | Hình bên có bao nhiêu hình tứ giác? | 10 | Có 10 hình tứ giác: ABCD, ADHE, ADIF, ADKG, BCHE, BCIF, BCKG, EFIH, EGKH, FGKI. |

### Đường gấp khúc, độ dài đường gấp khúc

Mã `m2.broken_line` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Cộng, trừ có nhớ trong phạm vi 100

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Đường gấp khúc $ABCD$ có $AB = 2\,\text{cm}, BC = 3\,\text{cm}, CD = 9\,\text{cm}$ (xem hình). Độ dài đường gấp khúc $ABCD$ là bao nhiêu xăng-ti-mét? | 14 |  |
| 1 · làm quen | Đường gấp khúc $ABCD$ có $AB = 4\,\text{cm}, BC = 8\,\text{cm}, CD = 5\,\text{cm}$ (xem hình). Độ dài đường gấp khúc $ABCD$ là bao nhiêu xăng-ti-mét? | 17 |  |
| 2 · cơ bản | Đường gấp khúc $ABCDE$ có $AB = 12\,\text{cm}, BC = 6\,\text{cm}, CD = 15\,\text{cm}, DE = 18\,\text{cm}$ (xem hình). Độ dài đường gấp khúc $ABCDE$ là bao nhiêu xăng-ti-mét? | 51 |  |
| 2 · cơ bản | Đường gấp khúc $ABCD$ có $AB = 24\,\text{cm}, BC = 6\,\text{cm}, CD = 13\,\text{cm}$ (xem hình). Độ dài đường gấp khúc $ABCD$ là bao nhiêu xăng-ti-mét? | 43 |  |
| 3 · nâng cao | Đường gấp khúc $ABCD$ có $AB = 15\,\text{cm}, BC = 18\,\text{cm}, CD = 25\,\text{cm}$ (xem hình). Độ dài đường gấp khúc $ABCD$ là bao nhiêu xăng-ti-mét? | 58 |  |
| 3 · nâng cao | Đường gấp khúc $ABCDE$ có $AB = 24\,\text{cm}, BC = 20\,\text{cm}, CD = 17\,\text{cm}, DE = 11\,\text{cm}$ (xem hình). Độ dài đường gấp khúc $ABCDE$ là bao nhiêu xăng-ti-mét? | 72 |  |

### Ngày – giờ, giờ – phút, xem đồng hồ

Mã `m2.clock` · Học kì 1 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một ngày có bao nhiêu giờ? | 24 |  |
| 1 · làm quen | Đồng hồ trong hình chỉ mấy giờ? | 3 |  |
| 2 · cơ bản | Đồng hồ trong hình chỉ 8 giờ bao nhiêu phút? | 15 |  |
| 2 · cơ bản | Đồng hồ trong hình chỉ 11 giờ bao nhiêu phút? | 15 |  |
| 3 · nâng cao | Đồng hồ trong hình chỉ 6 giờ bao nhiêu phút? | 15 |  |
| 3 · nâng cao | 18 giờ còn gọi là mấy giờ chiều (hoặc tối)? | 6 |  |

### Ngày – tháng, xem lịch

Mã `m2.calendar` · Học kì 1 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Ngày 16 là Thứ Hai. Ngày 30 cùng tháng đó là thứ mấy? A. Chủ nhật  B. Thứ Năm  C. Thứ Hai  D. Thứ Ba | Thứ Hai |  |
| 1 · làm quen | Ngày 14 là Thứ Sáu. Ngày 28 cùng tháng đó là thứ mấy? A. Thứ Bảy  B. Thứ Hai  C. Thứ Năm  D. Thứ Sáu | Thứ Sáu |  |
| 2 · cơ bản | Ngày 6 là Thứ Sáu. Ngày 10 cùng tháng đó là thứ mấy? A. Thứ Hai  B. Thứ Ba  C. Thứ Sáu  D. Thứ Tư | Thứ Ba |  |
| 2 · cơ bản | Ngày 20 là Thứ Hai. Ngày 21 cùng tháng đó là thứ mấy? A. Thứ Ba  B. Thứ Sáu  C. Thứ Hai  D. Thứ Tư | Thứ Ba |  |
| 3 · nâng cao | Hôm nay là ngày 3. Sau đúng 2 tuần lễ nữa là ngày bao nhiêu (cùng tháng)? | 17 |  |
| 3 · nâng cao | Ngày 5 là Thứ Năm. Ngày 11 cùng tháng đó là thứ mấy? A. Thứ Năm  B. Thứ Ba  C. Thứ Bảy  D. Thứ Tư | Thứ Tư |  |

### Phép nhân, phép chia. Thừa số, tích; số bị chia, số chia, thương

Mã `m2.mul_div_terms` · Học kì 2 · Vững sau ít nhất 5 câu · Cần trước: Cộng, trừ có nhớ trong phạm vi 100

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Trong phép chia $20 : 5 = 4$, số $20$ được gọi là gì? A. thừa số  B. tích  C. số bị chia  D. số chia  E. thương | số bị chia |  |
| 1 · làm quen | Có 20 cái kẹo chia đều cho 5 bạn. Mỗi bạn được mấy cái kẹo? | 4 |  |
| 2 · cơ bản | Viết tổng thành phép nhân: $5 + 5 + 5 + 5 + 5 = 5 \times \square$ | 5 |  |
| 2 · cơ bản | Trong phép chia $40 : 5 = 8$, số $8$ được gọi là gì? A. thừa số  B. tích  C. số bị chia  D. số chia  E. thương | thương |  |
| 3 · nâng cao | Có 18 cây bút màu chia đều cho 2 bạn. Mỗi bạn được mấy cây bút màu? | 9 |  |
| 3 · nâng cao | Viết tổng thành phép nhân: $2 + 2 + 2 + 2 + 2 + 2 + 2 + 2 = 2 \times \square$ | 8 |  |

### Bảng nhân 2, 5; bảng chia 2, 5

Mã `m2.mul_div_2_5` · Học kì 2 · Vững sau ít nhất 5 câu · Cần trước: Phép nhân, phép chia. Thừa số, tích; số bị chia, số chia, thương

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $35 : 5$ | 7 |  |
| 1 · làm quen | Tính: $10 : 2$ | 5 |  |
| 2 · cơ bản | Hoa có 20 cái kẹo, chia vào các túi, mỗi túi 2 cái. Được mấy túi? | 10 |  |
| 2 · cơ bản | Nam có 14 cái kẹo, chia vào các túi, mỗi túi 2 cái. Được mấy túi? | 7 |  |
| 3 · nâng cao | Mỗi chiếc xe đạp có 2 bánh. Hỏi 1 chiếc xe đạp có bao nhiêu bánh? | 2 |  |
| 3 · nâng cao | Tính: $4 : 2$ | 2 |  |

### Khối trụ, khối cầu

Mã `m2.solids` · Học kì 2 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Đồ vật «lon nước ngọt» có dạng khối gì? A. Khối trụ  B. Khối cầu  C. Khối lập phương  D. Khối hộp chữ nhật | Khối trụ |  |
| 1 · làm quen | Đồ vật «quả bóng» có dạng khối gì? A. Khối trụ  B. Khối cầu  C. Khối lập phương  D. Khối hộp chữ nhật | Khối cầu |  |
| 2 · cơ bản | Đồ vật «viên bi» có dạng khối gì? A. Khối trụ  B. Khối cầu  C. Khối lập phương  D. Khối hộp chữ nhật | Khối cầu |  |
| 2 · cơ bản | Đồ vật «viên bi» có dạng khối gì? A. Khối trụ  B. Khối cầu  C. Khối lập phương  D. Khối hộp chữ nhật | Khối cầu |  |
| 3 · nâng cao | Đồ vật «hộp bánh» có dạng khối gì? A. Khối trụ  B. Khối cầu  C. Khối lập phương  D. Khối hộp chữ nhật | Khối hộp chữ nhật |  |
| 3 · nâng cao | Đồ vật «lon nước ngọt» có dạng khối gì? A. Khối trụ  B. Khối cầu  C. Khối lập phương  D. Khối hộp chữ nhật | Khối trụ |  |

### Các số trong phạm vi 1000 (trăm, chục, đơn vị)

Mã `m2.numbers_1000` · Học kì 2 · Vững sau ít nhất 5 câu · Cần trước: So sánh các số trong phạm vi 100

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Số gồm 3 trăm, 4 chục và 3 đơn vị viết là số nào? | 343 |  |
| 1 · làm quen | Số gồm 4 trăm, 7 chục và 6 đơn vị viết là số nào? | 476 |  |
| 2 · cơ bản | Trong số 587, chữ số hàng trăm là chữ số nào? | 5 |  |
| 2 · cơ bản | Số gồm 7 trăm, 0 chục và 8 đơn vị viết là số nào? | 708 |  |
| 3 · nâng cao | Số gồm 7 trăm, 6 chục và 1 đơn vị viết là số nào? | 761 |  |
| 3 · nâng cao | Số gồm 9 trăm, 3 chục và 6 đơn vị viết là số nào? | 936 |  |

### Số có ba chữ số. Viết số thành tổng trăm, chục, đơn vị. So sánh

Mã `m2.place_value_1000` · Học kì 2 · Vững sau ít nhất 5 câu · Cần trước: Các số trong phạm vi 1000 (trăm, chục, đơn vị)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Chọn dấu thích hợp: $385 \;\square\; 304$ A. <  B. >  C. = | > |  |
| 1 · làm quen | Số tròn trăm liền sau số 700 là số nào? | 800 |  |
| 2 · cơ bản | Số tròn trăm liền sau số 500 là số nào? | 600 |  |
| 2 · cơ bản | Điền số thích hợp: $597 = 500 + \square + 7$ | 90 |  |
| 3 · nâng cao | Chọn dấu thích hợp: $638 \;\square\; 617$ A. <  B. >  C. = | > |  |
| 3 · nâng cao | Số tròn trăm liền sau số 700 là số nào? | 800 |  |

### Đơn vị đo độ dài (cm, dm, m, km)

Mã `m2.length_units` · Học kì 2 · Vững sau ít nhất 5 câu · Cần trước: Cộng, trừ có nhớ trong phạm vi 100

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Điền số thích hợp: $1\,\text{km} = \square\,\text{m}$ | 1000 |  |
| 1 · làm quen | Điền số thích hợp: $1\,\text{m} = \square\,\text{cm}$ | 100 |  |
| 2 · cơ bản | Điền số thích hợp: $3\,\text{dm}\;4\,\text{cm} = \square\,\text{cm}$ | 34 |  |
| 2 · cơ bản | Điền số thích hợp: $3\,\text{m} = \square\,\text{cm}$ | 300 |  |
| 3 · nâng cao | Điền số thích hợp: $7\,\text{m} = \square\,\text{cm}$ | 700 |  |
| 3 · nâng cao | Điền số thích hợp: $4\,\text{m}\;4\,\text{cm} = \square\,\text{cm}$ | 404 |  |

### Tiền Việt Nam

Mã `m2.money` · Học kì 2 · Vững sau ít nhất 5 câu · Cần trước: Cộng, trừ trong phạm vi 1000

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Mẹ có một tờ 500 đồng và một tờ 200 đồng. Mẹ có tất cả bao nhiêu đồng? | 700 |  |
| 1 · làm quen | Mẹ có một tờ 100 đồng và một tờ 200 đồng. Mẹ có tất cả bao nhiêu đồng? | 300 |  |
| 2 · cơ bản | An mua một cái bút giá 100 đồng và đưa cô bán hàng tờ 200 đồng. Cô trả lại An bao nhiêu đồng? | 100 |  |
| 2 · cơ bản | An mua một cái bút giá 200 đồng và đưa cô bán hàng tờ 1000 đồng. Cô trả lại An bao nhiêu đồng? | 800 |  |
| 3 · nâng cao | An mua một cái bút giá 800 đồng và đưa cô bán hàng tờ 1000 đồng. Cô trả lại An bao nhiêu đồng? | 200 |  |
| 3 · nâng cao | An mua một cái bút giá 100 đồng và đưa cô bán hàng tờ 200 đồng. Cô trả lại An bao nhiêu đồng? | 100 |  |

### Cộng, trừ trong phạm vi 1000

Mã `m2.add_sub_1000` · Học kì 2 · Vững sau ít nhất 5 câu · Cần trước: Cộng, trừ có nhớ trong phạm vi 100, Các số trong phạm vi 1000 (trăm, chục, đơn vị)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $100 + 100$ | 200 |  |
| 1 · làm quen | Tính: $700 - 400$ | 300 |  |
| 2 · cơ bản | Tính: $824 + 99$ | 923 |  |
| 2 · cơ bản | Tính: $204 - 11$ | 193 |  |
| 3 · nâng cao | Tính: $488 - 104$ | 384 |  |
| 3 · nâng cao | Tính: $641 - 174$ | 467 |  |

### Thu thập, kiểm đếm số liệu. Biểu đồ tranh. Chắc chắn, có thể, không thể

Mã `m2.data_chance` · Học kì 2 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Biểu đồ tranh (mỗi ⭐ là 1 bông hoa điểm tốt):  Lớp 2A: ⭐ ⭐ ⭐ ⭐ ⭐ ⭐ ⭐  Lớp 2B: ⭐ ⭐ ⭐ ⭐ ⭐  Lớp 2C: ⭐ ⭐ ⭐ ⭐ ⭐ ⭐  Lớp 2A nhiều hơn lớp 2B bao nhiêu bông hoa? | 2 |  |
| 1 · làm quen | Biểu đồ tranh (mỗi 🌸 là 1 bông hoa điểm tốt):  Lớp 2A: 🌸 🌸 🌸 🌸 🌸  Lớp 2B: 🌸 🌸  Lớp 2C: 🌸 🌸 🌸  Lớp 2A nhiều hơn lớp 2B bao nhiêu bông hoa? | 3 |  |
| 2 · cơ bản | Biểu đồ tranh (mỗi 🌸 là 1 bông hoa điểm tốt):  Lớp 2A: 🌸 🌸 🌸  Lớp 2B: 🌸 🌸 🌸 🌸  Lớp 2C: 🌸 🌸 🌸  Lớp 2A có bao nhiêu bông hoa? | 3 |  |
| 2 · cơ bản | Trong hộp có 5 viên bi đỏ và 0 viên bi xanh. Lấy ra 1 viên bi. Viên bi lấy ra … là bi vàng. A. Chắc chắn  B. Có thể  C. Không thể | Không thể |  |
| 3 · nâng cao | Biểu đồ tranh (mỗi ⭐ là 1 bông hoa điểm tốt):  Lớp 2A: ⭐ ⭐ ⭐ ⭐  Lớp 2B: ⭐ ⭐ ⭐ ⭐ ⭐ ⭐  Lớp 2C: ⭐ ⭐ ⭐ ⭐ ⭐ ⭐  Lớp 2C nhiều hơn lớp 2A bao nhiêu bông hoa? | 2 |  |
| 3 · nâng cao | Trong hộp có 2 viên bi đỏ và 1 viên bi xanh. Lấy ra 1 viên bi. Viên bi lấy ra … là bi vàng. A. Chắc chắn  B. Có thể  C. Không thể | Không thể |  |

## Lớp 3

### Tìm thành phần trong phép cộng, phép trừ, phép nhân, phép chia

Mã `m3.find_component` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Cộng, trừ trong phạm vi 1000

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tìm $x$, biết: $884 - x = 467$ | 417 |  |
| 1 · làm quen | Tìm $x$, biết: $700 - x = 481$ | 219 |  |
| 2 · cơ bản | Tìm $x$, biết: $523 - x = 188$ | 335 |  |
| 2 · cơ bản | Tìm $x$, biết: $x \times 7 = 70$ | 10 |  |
| 3 · nâng cao | Tìm $x$, biết: $x + 483 = 972$ | 489 |  |
| 3 · nâng cao | Tìm $x$, biết: $90 : x = 9$ | 10 |  |

### Bảng nhân, bảng chia 3 đến 9

Mã `m3.mul_div_tables` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Bảng nhân 2, 5; bảng chia 2, 5

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $14 : 2$ | 7 |  |
| 1 · làm quen | Tính: $12 : 4$ | 3 |  |
| 2 · cơ bản | Tính: $18 : 6$ | 3 |  |
| 2 · cơ bản | Tính: $48 : 8$ | 6 |  |
| 3 · nâng cao | Tính: $8 \times 4$ | 32 |  |
| 3 · nâng cao | Tính: $2 \times 5$ | 10 |  |

### Một phần mấy

Mã `m3.fraction_of` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Bảng nhân, bảng chia 3 đến 9

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tìm $\frac{1}{7}$ của $56$. | 8 |  |
| 1 · làm quen | Mẹ có 14 cái kẹo, mẹ cho em $\frac{1}{7}$ số cái kẹo đó. Em được mấy cái kẹo? | 2 |  |
| 2 · cơ bản | Tìm $\frac{1}{5}$ của $25$. | 5 |  |
| 2 · cơ bản | Mẹ có 20 viên bi, mẹ cho em $\frac{1}{4}$ số viên bi đó. Em được mấy viên bi? | 5 |  |
| 3 · nâng cao | $\frac{1}{9}$ của một số là $7$. Số đó là bao nhiêu? | 63 |  |
| 3 · nâng cao | Mẹ có 16 cái kẹo, mẹ cho em $\frac{1}{8}$ số cái kẹo đó. Em được mấy cái kẹo? | 2 |  |

### Trung điểm. Hình tròn (tâm, bán kính, đường kính). Góc vuông

Mã `m3.geometry_basic` · Học kì 1 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Hình vuông ABCD có cạnh AB = 5 cm. Cạnh CD dài bao nhiêu xăng-ti-mét? | 5 |  |
| 1 · làm quen | M là trung điểm của đoạn thẳng AB. Biết AB = 6 cm. Đoạn thẳng AM dài bao nhiêu xăng-ti-mét? | 3 |  |
| 2 · cơ bản | Hình tròn tâm O có đường kính 34 cm. Bán kính của hình tròn đó dài bao nhiêu xăng-ti-mét? | 17 |  |
| 2 · cơ bản | Hình tứ giác có mấy đỉnh? | 4 |  |
| 3 · nâng cao | Hình tròn tâm O có bán kính 15 cm. Đường kính của hình tròn đó dài bao nhiêu xăng-ti-mét? | 30 |  |
| 3 · nâng cao | Hình vuông ABCD có cạnh AB = 4 cm. Cạnh CD dài bao nhiêu xăng-ti-mét? | 4 |  |

### Nhân số có hai, ba chữ số với số có một chữ số

Mã `m3.mul_by_one_digit` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Bảng nhân, bảng chia 3 đến 9

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $16 \times 4$ | 64 |  |
| 1 · làm quen | Tính: $20 \times 2$ | 40 |  |
| 2 · cơ bản | Tính: $60 \times 4$ | 240 |  |
| 2 · cơ bản | Tính: $86 \times 6$ | 516 |  |
| 3 · nâng cao | Tính: $377 \times 4$ | 1508 |  |
| 3 · nâng cao | Tính: $780 \times 3$ | 2340 |  |

### Gấp, giảm một số lần. So sánh số lớn gấp mấy lần số bé

Mã `m3.times_more_less` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Bảng nhân, bảng chia 3 đến 9

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Giảm 60 đi 6 lần được bao nhiêu? | 10 |  |
| 1 · làm quen | Lan có 2 con tem, anh của Lan có số tem gấp 2 lần số tem của Lan. Anh có bao nhiêu con tem? | 4 |  |
| 2 · cơ bản | Gấp 13 lên 9 lần được bao nhiêu? | 117 |  |
| 2 · cơ bản | Số lớn là 65, số bé là 13. Số lớn gấp mấy lần số bé? | 5 |  |
| 3 · nâng cao | Số lớn là 56, số bé là 14. Số lớn gấp mấy lần số bé? | 4 |  |
| 3 · nâng cao | Số lớn là 72, số bé là 8. Số lớn gấp mấy lần số bé? | 9 |  |

### Phép chia hết, phép chia có dư

Mã `m3.div_remainder` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Bảng nhân, bảng chia 3 đến 9

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Trong phép chia cho 6, số dư lớn nhất có thể là bao nhiêu? | 5 |  |
| 1 · làm quen | Thực hiện phép chia $29 : 8$. Số dư là bao nhiêu? | 5 |  |
| 2 · cơ bản | Thực hiện phép chia $10 : 4$. Số dư là bao nhiêu? | 2 |  |
| 2 · cơ bản | Thực hiện phép chia $52 : 3$. Thương là bao nhiêu? | 17 |  |
| 3 · nâng cao | Trong phép chia cho 5, số dư lớn nhất có thể là bao nhiêu? | 4 |  |
| 3 · nâng cao | Thực hiện phép chia $22 : 9$. Số dư là bao nhiêu? | 4 |  |

### Chia số có hai, ba chữ số cho số có một chữ số

Mã `m3.div_by_one_digit` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Phép chia hết, phép chia có dư

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $60 : 3$ | 20 |  |
| 1 · làm quen | Tính: $32 : 2$ | 16 |  |
| 2 · cơ bản | Tính: $68 : 4$ | 17 |  |
| 2 · cơ bản | Tính: $129 : 3$ | 43 |  |
| 3 · nâng cao | Tính: $472 : 4$ | 118 |  |
| 3 · nâng cao | Tính: $420 : 3$ | 140 |  |

### Bài toán giải bằng hai bước tính

Mã `m3.two_step_problem` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Gấp, giảm một số lần. So sánh số lớn gấp mấy lần số bé

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Thùng thứ nhất có 34 lít dầu, thùng thứ hai có nhiều hơn thùng thứ nhất 15 lít. Cả hai thùng có bao nhiêu lít dầu? | 83 |  |
| 1 · làm quen | Mua 3 quyển vở, mỗi quyển giá 7000 đồng. Đưa cô bán hàng 50000 đồng. Cô trả lại bao nhiêu đồng? | 29000 |  |
| 2 · cơ bản | Bao gạo thứ nhất nặng 25 kg, bao thứ hai nặng gấp 4 lần bao thứ nhất. Cả hai bao nặng bao nhiêu ki-lô-gam? | 125 |  |
| 2 · cơ bản | Mua 2 quyển vở, mỗi quyển giá 4000 đồng. Đưa cô bán hàng 20000 đồng. Cô trả lại bao nhiêu đồng? | 12000 |  |
| 3 · nâng cao | Thùng thứ nhất có 67 lít dầu, thùng thứ hai có nhiều hơn thùng thứ nhất 18 lít. Cả hai thùng có bao nhiêu lít dầu? | 152 |  |
| 3 · nâng cao | Bao gạo thứ nhất nặng 14 kg, bao thứ hai nặng gấp 5 lần bao thứ nhất. Cả hai bao nặng bao nhiêu ki-lô-gam? | 84 |  |

### Mi-li-mét, gam, mi-li-lít, nhiệt độ

Mã `m3.units_small` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Đơn vị đo độ dài (cm, dm, m, km)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Điền số thích hợp: $4\,\text{kg} = \square\,\text{g}$ | 4000 |  |
| 1 · làm quen | Một chai nước 3 lít. Rót ra các cốc, mỗi cốc 250 ml. Rót được bao nhiêu cốc? | 12 |  |
| 2 · cơ bản | Điền số thích hợp: $9\,\text{kg}\;100\,\text{g} = \square\,\text{g}$ | 9100 |  |
| 2 · cơ bản | Buổi sáng nhiệt độ là 16 °C, buổi trưa tăng thêm 2 °C. Buổi trưa nhiệt độ là bao nhiêu độ C? | 18 |  |
| 3 · nâng cao | Buổi sáng nhiệt độ là 19 °C, buổi trưa tăng thêm 3 °C. Buổi trưa nhiệt độ là bao nhiêu độ C? | 22 |  |
| 3 · nâng cao | Điền số thích hợp: $3\,\text{cm}\;3\,\text{mm} = \square\,\text{mm}$ | 33 |  |

### Biểu thức số. Tính giá trị của biểu thức

Mã `m3.order_of_operations` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Bảng nhân, bảng chia 3 đến 9, Cộng, trừ trong phạm vi 1000

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính giá trị của biểu thức: $24 + 9 \times 7$ | 87 |  |
| 1 · làm quen | Tính giá trị của biểu thức: $39 + 3 \times 5$ | 54 |  |
| 2 · cơ bản | Tính giá trị của biểu thức: $\left(38 + 6\right) \times 5$ | 220 |  |
| 2 · cơ bản | Tính giá trị của biểu thức: $8 \times \left(12 - 9\right)$ | 24 |  |
| 3 · nâng cao | Tính giá trị của biểu thức: $26 \times 2 + 8 \times 9$ | 124 |  |
| 3 · nâng cao | Tính giá trị của biểu thức: $\left(8 + 9\right) \times 9 - 8$ | 145 |  |

### Các số đến 100 000. So sánh, làm tròn số. Chữ số La Mã

Mã `m3.numbers_100000` · Học kì 2 · Vững sau ít nhất 5 câu · Cần trước: Số có ba chữ số. Viết số thành tổng trăm, chục, đơn vị. So sánh

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Làm tròn số $6327$ đến hàng trăm ta được số nào? | 6300 |  |
| 1 · làm quen | Trong số $5858$, chữ số ở hàng chục là chữ số nào? | 5 |  |
| 2 · cơ bản | Chọn dấu thích hợp: $82\,294 \;\square\; 82\,294$ A. <  B. >  C. = | = |  |
| 2 · cơ bản | Chọn dấu thích hợp: $53\,605 \;\square\; 53\,605$ A. <  B. >  C. = | = |  |
| 3 · nâng cao | Trong số $64\,410$, chữ số ở hàng chục là chữ số nào? | 1 |  |
| 3 · nâng cao | Làm tròn số $44\,272$ đến hàng nghìn ta được số nào? | 44000 |  |

### Chu vi, diện tích hình chữ nhật, hình vuông

Mã `m3.perimeter_area` · Học kì 2 · Vững sau ít nhất 5 câu · Cần trước: Nhân số có hai, ba chữ số với số có một chữ số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Hình vuông có cạnh 16 cm. Tính chu vi hình vuông (cm). | 64 |  |
| 1 · làm quen | Hình tam giác ABC có các cạnh AB = 5 cm, BC = 15 cm, CA = 14 cm. Tính chu vi hình tam giác (cm). | 34 |  |
| 2 · cơ bản | Hình vuông có cạnh 2 cm. Tính diện tích hình vuông (cm²). | 4 |  |
| 2 · cơ bản | Hình chữ nhật có chiều dài 10 cm, chiều rộng 9 cm. Tính chu vi hình chữ nhật (cm). | 38 |  |
| 3 · nâng cao | Hình tam giác ABC có các cạnh AB = 6 cm, BC = 14 cm, CA = 10 cm. Tính chu vi hình tam giác (cm). | 30 |  |
| 3 · nâng cao | Hình vuông có cạnh 9 cm. Tính diện tích hình vuông (cm²). | 81 |  |

### Cộng, trừ trong phạm vi 100 000

Mã `m3.add_sub_100000` · Học kì 2 · Vững sau ít nhất 5 câu · Cần trước: Các số đến 100 000. So sánh, làm tròn số. Chữ số La Mã

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $9838 + 6033$ | 15871 |  |
| 1 · làm quen | Tính: $7475 - 1208$ | 6267 |  |
| 2 · cơ bản | Tính: $85\,225 - 37\,521$ | 47704 |  |
| 2 · cơ bản | Tính: $71\,041 - 40\,472$ | 30569 |  |
| 3 · nâng cao | Tính: $93\,553 - 16\,619$ | 76934 |  |
| 3 · nâng cao | Tính: $11\,174 + 20\,607$ | 31781 |  |

### Nhân, chia số có bốn, năm chữ số với (cho) số có một chữ số

Mã `m3.mul_div_100000` · Học kì 2 · Vững sau ít nhất 5 câu · Cần trước: Nhân số có hai, ba chữ số với số có một chữ số, Chia số có hai, ba chữ số cho số có một chữ số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $5201 \times 5$ | 26005 |  |
| 1 · làm quen | Tính: $13\,164 : 6$ | 2194 |  |
| 2 · cơ bản | Tính: $13\,148 \times 6$ | 78888 |  |
| 2 · cơ bản | Tính: $67\,356 : 6$ | 11226 |  |
| 3 · nâng cao | Tính: $8252 \times 6$ | 49512 |  |
| 3 · nâng cao | Tính: $14\,748 \times 4$ | 58992 |  |

### Xem đồng hồ. Tháng – năm. Tiền Việt Nam

Mã `m3.clock_month_money` · Học kì 2 · Vững sau ít nhất 5 câu · Cần trước: Ngày – giờ, giờ – phút, xem đồng hồ

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Bộ phim bắt đầu lúc 12 giờ 30 phút và kéo dài 45 phút. Phim kết thúc lúc 13 giờ bao nhiêu phút? | 15 |  |
| 1 · làm quen | Đồng hồ trong hình chỉ 10 giờ bao nhiêu phút? | 15 |  |
| 2 · cơ bản | Đồng hồ trong hình chỉ 3 giờ bao nhiêu phút? | 55 |  |
| 2 · cơ bản | Bộ phim bắt đầu lúc 7 giờ 0 phút và kéo dài 45 phút. Phim kết thúc lúc 7 giờ bao nhiêu phút? | 45 |  |
| 3 · nâng cao | Em có các tờ tiền 50000 đồng, 1000 đồng và 10000 đồng. Em có tất cả bao nhiêu đồng? | 61000 |  |
| 3 · nâng cao | Em có các tờ tiền 5000 đồng, 2000 đồng và 20000 đồng. Em có tất cả bao nhiêu đồng? | 27000 |  |

### Bảng số liệu. Khả năng xảy ra của một sự kiện

Mã `m3.data_table` · Học kì 2 · Vững sau ít nhất 5 câu · Cần trước: Thu thập, kiểm đếm số liệu. Biểu đồ tranh. Chắc chắn, có thể, không thể

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Túi có 3 quả bóng đỏ và 4 quả bóng xanh. Lấy 1 quả, … lấy được quả bóng xanh. A. Chắc chắn  B. Có thể  C. Không thể | Có thể |  |
| 1 · làm quen | Túi có 3 quả bóng đỏ và 3 quả bóng xanh. Lấy 1 quả, … lấy được quả bóng đỏ. A. Chắc chắn  B. Có thể  C. Không thể | Có thể |  |
| 2 · cơ bản | Bảng số liệu:  \| Bạn \| Hoa \| Mai \| An \| Lan \| \|---\|---\|---\|---\|---\| \| Số sách đã đọc \| 13 \| 16 \| 15 \| 13 \|  Cả bốn bạn đã đọc tất cả bao nhiêu quyển sách? | 57 |  |
| 2 · cơ bản | Bảng số liệu:  \| Bạn \| Hoa \| Nam \| Hà \| Mai \| \|---\|---\|---\|---\|---\| \| Số sách đã đọc \| 18 \| 25 \| 23 \| 18 \|  Hoa đã đọc bao nhiêu quyển sách? | 18 |  |
| 3 · nâng cao | Bảng số liệu:  \| Bạn \| Tú \| Bình \| Mai \| An \| \|---\|---\|---\|---\|---\| \| Số sách đã đọc \| 5 \| 5 \| 14 \| 5 \|  Tú đã đọc bao nhiêu quyển sách? | 5 |  |
| 3 · nâng cao | Túi có 3 quả bóng đỏ và 2 quả bóng xanh. Lấy 1 quả, … lấy được quả bóng xanh. A. Chắc chắn  B. Có thể  C. Không thể | Có thể |  |

## Lớp 4

### Số có nhiều chữ số – hàng và lớp, làm tròn, so sánh. Số chẵn, số lẻ

Mã `m4.numbers_large` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Các số đến 100 000. So sánh, làm tròn số. Chữ số La Mã

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Số $6108$ là số chẵn hay số lẻ? A. Số chẵn  B. Số lẻ | Số chẵn |  |
| 1 · làm quen | Làm tròn số $995\,613$ đến hàng trăm nghìn ta được số nào? | 1000000 |  |
| 2 · cơ bản | Số lẻ liền sau số 64 là số nào? | 65 |  |
| 2 · cơ bản | Chọn dấu thích hợp: $356\,198 \;\square\; 355\,198$ A. <  B. >  C. = | > |  |
| 3 · nâng cao | Làm tròn số $511\,468\,068$ đến hàng chục nghìn ta được số nào? | 511470000 |  |
| 3 · nâng cao | Trong số $343\,384\,100$, chữ số hàng chục nghìn là chữ số nào? | 8 |  |

### Biểu thức chứa chữ

Mã `m4.letter_expr` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Biểu thức số. Tính giá trị của biểu thức

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính giá trị của biểu thức $(a + b) \times c$ với $a = 44$, $b = 8$, $c = 4$. | 208 |  |
| 1 · làm quen | Tính giá trị của biểu thức $a + b \times c$ với $a = 43$, $b = 4$, $c = 4$. | 59 |  |
| 2 · cơ bản | Tính giá trị của biểu thức $a \times b - c$ với $a = 12$, $b = 3$, $c = 5$. | 31 |  |
| 2 · cơ bản | Tính giá trị của biểu thức $a - b + c$ với $a = 36$, $b = 4$, $c = 3$. | 35 |  |
| 3 · nâng cao | Tính giá trị của biểu thức $a \times b - c$ với $a = 7$, $b = 2$, $c = 6$. | 8 |  |
| 3 · nâng cao | Tính giá trị của biểu thức $a + b \times c$ với $a = 10$, $b = 9$, $c = 4$. | 46 |  |

### Giải bài toán có ba bước tính

Mã `m4.three_step_problem` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Bài toán giải bằng hai bước tính

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Mẹ mua 3 hộp sữa, mỗi hộp 20000 đồng và 5 gói bánh, mỗi gói 3000 đồng. Mẹ đưa 100000 đồng. Mẹ được trả lại bao nhiêu đồng? | 25000 |  |
| 1 · làm quen | Mẹ mua 4 hộp sữa, mỗi hộp 12000 đồng và 4 gói bánh, mỗi gói 5000 đồng. Mẹ đưa 100000 đồng. Mẹ được trả lại bao nhiêu đồng? | 32000 |  |
| 2 · cơ bản | Một cửa hàng có 3 thùng táo và 4 thùng cam, mỗi thùng có 28 kg. Cửa hàng đã bán 24 kg. Cửa hàng còn lại bao nhiêu ki-lô-gam hoa quả? | 172 |  |
| 2 · cơ bản | Một cửa hàng có 3 thùng táo và 5 thùng cam, mỗi thùng có 33 kg. Cửa hàng đã bán 21 kg. Cửa hàng còn lại bao nhiêu ki-lô-gam hoa quả? | 243 |  |
| 3 · nâng cao | Mẹ mua 4 hộp sữa, mỗi hộp 7000 đồng và 5 gói bánh, mỗi gói 9000 đồng. Mẹ đưa 100000 đồng. Mẹ được trả lại bao nhiêu đồng? | 27000 |  |
| 3 · nâng cao | Một cửa hàng có 6 thùng táo và 2 thùng cam, mỗi thùng có 40 kg. Cửa hàng đã bán 8 kg. Cửa hàng còn lại bao nhiêu ki-lô-gam hoa quả? | 312 |  |

### Góc nhọn, góc tù, góc bẹt. Đo góc

Mã `m4.angles` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Trung điểm. Hình tròn (tâm, bán kính, đường kính). Góc vuông

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Góc bẹt được chia thành hai góc, một góc bằng $124^\circ$. Góc còn lại bằng bao nhiêu độ? | 56 |  |
| 1 · làm quen | Góc có số đo $85^\circ$ là góc gì? A. Góc nhọn  B. Góc vuông  C. Góc tù  D. Góc bẹt | Góc nhọn |  |
| 2 · cơ bản | Góc vuông được chia thành hai góc, một góc bằng $44^\circ$. Góc còn lại bằng bao nhiêu độ? | 46 |  |
| 2 · cơ bản | Góc vuông được chia thành hai góc, một góc bằng $11^\circ$. Góc còn lại bằng bao nhiêu độ? | 79 |  |
| 3 · nâng cao | Góc có số đo $16^\circ$ là góc gì? A. Góc nhọn  B. Góc vuông  C. Góc tù  D. Góc bẹt | Góc nhọn |  |
| 3 · nâng cao | Góc có số đo $90^\circ$ là góc gì? A. Góc nhọn  B. Góc vuông  C. Góc tù  D. Góc bẹt | Góc vuông |  |

### Yến, tạ, tấn. Mét vuông. Giây, thế kỉ

Mã `m4.units` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Mi-li-mét, gam, mi-li-lít, nhiệt độ

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Năm 1321 thuộc thế kỉ thứ bao nhiêu? (Viết số, ví dụ 21.) | 14 |  |
| 1 · làm quen | Điền số thích hợp: $6\,\text{tạ} = \square\,\text{kg}$ | 600 |  |
| 2 · cơ bản | Năm 1367 thuộc thế kỉ thứ bao nhiêu? (Viết số, ví dụ 21.) | 14 |  |
| 2 · cơ bản | Điền số thích hợp: $8\,\text{giờ} = \square\,\text{phút}$ | 480 |  |
| 3 · nâng cao | Điền số thích hợp: $3\,\text{thế kỉ} = \square\,\text{năm}$ | 300 |  |
| 3 · nâng cao | Điền số thích hợp: $3\,\text{thế kỉ} = \square\,\text{năm}$ | 300 |  |

### Cộng, trừ các số có nhiều chữ số

Mã `m4.add_sub_large` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Cộng, trừ trong phạm vi 100 000

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $4781 + 631$ | 5412 |  |
| 1 · làm quen | Tính: $9868 - 6348$ | 3520 |  |
| 2 · cơ bản | Tính: $92\,122 - 33\,191$ | 58931 |  |
| 2 · cơ bản | Tính: $98\,453 - 24\,131$ | 74322 |  |
| 3 · nâng cao | Tính: $459\,878 + 825\,714$ | 1285592 |  |
| 3 · nâng cao | Tính: $529\,321 + 986\,179$ | 1515500 |  |

### Tính chất phép cộng, phép nhân. Nhân, chia với 10, 100, 1 000. Tính nhanh

Mã `m4.properties` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Nhân số có hai, ba chữ số với số có một chữ số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $302 \times 100$ | 30200 |  |
| 1 · làm quen | Tính bằng cách thuận tiện: $20 \times 82 \times 5$ | 8200 |  |
| 2 · cơ bản | Tính: $368000 : 1000$ | 368 |  |
| 2 · cơ bản | Tính: $84 \times 1000$ | 84000 |  |
| 3 · nâng cao | Tính bằng cách thuận tiện: $39 \times 6 + 39 \times 94$ | 3900 |  |
| 3 · nâng cao | Tính: $815 \times 100$ | 81500 |  |

### Tìm hai số khi biết tổng và hiệu

Mã `m4.sum_difference` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Cộng, trừ các số có nhiều chữ số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tổng của hai số là 51, hiệu của hai số là 25. Tìm số bé. | 13 |  |
| 1 · làm quen | Tổng của hai số là 72, hiệu của hai số là 34. Tìm số lớn. | 53 |  |
| 2 · cơ bản | Nam và Hoa có tất cả 123 viên bi. Nam có nhiều hơn Hoa 25 viên bi. Hoa có bao nhiêu viên bi? | 49 |  |
| 2 · cơ bản | Tổng của hai số là 188, hiệu của hai số là 30. Tìm số bé. | 79 |  |
| 3 · nâng cao | Tổng của hai số là 853, hiệu của hai số là 197. Tìm số lớn. | 525 |  |
| 3 · nâng cao | Tổng của hai số là 824, hiệu của hai số là 60. Tìm số lớn. | 442 |  |

### Đường thẳng vuông góc, song song. Hình bình hành, hình thoi

Mã `m4.lines_shapes` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Góc nhọn, góc tù, góc bẹt. Đo góc

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Hình thoi ABCD có cạnh 16 cm. Tính chu vi hình thoi (cm). | 64 |  |
| 1 · làm quen | Hình chữ nhật có mấy cặp cạnh song song? | 2 |  |
| 2 · cơ bản | Hình chữ nhật có mấy cặp cạnh song song? | 2 |  |
| 2 · cơ bản | Hình thoi ABCD có cạnh 9 cm. Tính chu vi hình thoi (cm). | 36 |  |
| 3 · nâng cao | Hình thoi ABCD có cạnh 6 cm. Tính chu vi hình thoi (cm). | 24 |  |
| 3 · nâng cao | Hình thoi có mấy cạnh bằng nhau? | 4 |  |

### Nhân, chia với số có một, hai chữ số

Mã `m4.mul_div_multi_digit` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Nhân, chia số có bốn, năm chữ số với (cho) số có một chữ số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $67 \times 89$ | 5963 |  |
| 1 · làm quen | Tính: $31 \times 30$ | 930 |  |
| 2 · cơ bản | Tính: $120 \times 86$ | 10320 |  |
| 2 · cơ bản | Tính: $1440 : 20$ | 72 |  |
| 3 · nâng cao | Tính: $2214 : 18$ | 123 |  |
| 3 · nâng cao | Tính: $9396 : 54$ | 174 |  |

### Tìm số trung bình cộng

Mã `m4.average` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Cộng, trừ các số có nhiều chữ số, Chia số có hai, ba chữ số cho số có một chữ số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tìm số trung bình cộng của các số: $33; 45; 42$. | 40 |  |
| 1 · làm quen | Tìm số trung bình cộng của các số: $30; 17; 37$. | 28 |  |
| 2 · cơ bản | Tìm số trung bình cộng của các số: $154; 139; 170; 165$. | 157 |  |
| 2 · cơ bản | Tìm số trung bình cộng của các số: $81; 61; 64; 58$. | 66 |  |
| 3 · nâng cao | Tìm số trung bình cộng của các số: $48; 64; 16; 30; 22$. | 36 |  |
| 3 · nâng cao | Tìm số trung bình cộng của các số: $213; 194; 172; 185; 186$. | 190 |  |

### Bài toán liên quan đến rút về đơn vị

Mã `m4.unitary` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Nhân, chia số có bốn, năm chữ số với (cho) số có một chữ số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | 9 hộp bút như nhau có 27 cái bút. Hỏi 4 hộp bút như thế có bao nhiêu cái bút? | 12 |  |
| 1 · làm quen | 4 thùng như nhau có 36 chai nước. Hỏi 5 thùng như thế có bao nhiêu chai nước? | 45 |  |
| 2 · cơ bản | 3 túi gạo như nhau có 33 kg gạo. Hỏi 9 túi gạo như thế có bao nhiêu kg gạo? | 99 |  |
| 2 · cơ bản | 4 hộp bút như nhau có 108 cái bút. Hỏi 12 hộp bút như thế có bao nhiêu cái bút? | 324 |  |
| 3 · nâng cao | 4 túi gạo như nhau có 36 kg gạo. Hỏi 7 túi gạo như thế có bao nhiêu kg gạo? | 63 |  |
| 3 · nâng cao | 9 túi gạo như nhau có 135 kg gạo. Hỏi 3 túi gạo như thế có bao nhiêu kg gạo? | 45 |  |

### Dãy số liệu. Biểu đồ cột. Số lần xuất hiện của một sự kiện

Mã `m4.statistics` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Bảng số liệu. Khả năng xảy ra của một sự kiện

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Cho dãy số liệu: 1, 1, 5, 1, 9, 2, 4. Dãy số liệu có bao nhiêu số? | 7 |  |
| 1 · làm quen | Biểu đồ cột số cây trồng được:  - Tháng 1: ▇▇▇▇▇▇▇▇▇ 90 - Tháng 2: ▇▇▇▇▇▇▇▇ 85 - Tháng 3: ▇▇ 25 - Tháng 4: ▇▇▇▇▇▇▇▇ 85  Cả bốn tháng trồng được bao nhiêu cây? | 285 |  |
| 2 · cơ bản | Cho dãy số liệu: 5, 8, 8, 9, 3. Dãy số liệu có bao nhiêu số? | 5 |  |
| 2 · cơ bản | Tung một đồng xu 11 lần, có 9 lần xuất hiện mặt sấp. Có bao nhiêu lần xuất hiện mặt ngửa? | 2 |  |
| 3 · nâng cao | Biểu đồ cột số cây trồng được:  - Tháng 1: ▇▇▇▇▇▇▇ 70 - Tháng 2: ▇▇▇▇▇▇▇▇▇▇▇▇ 120 - Tháng 3: ▇▇▇▇▇▇▇ 70 - Tháng 4: ▇▇▇▇▇▇ 60  Tháng nào trồng được nhiều cây nhất? A. Tháng 1  B. Tháng 2  C. Tháng 3  D. Tháng 4 | Tháng 2 |  |
| 3 · nâng cao | Tung một đồng xu 29 lần, có 28 lần xuất hiện mặt sấp. Có bao nhiêu lần xuất hiện mặt ngửa? | 1 |  |

### Phân số – khái niệm, tính chất cơ bản, quy đồng, so sánh

Mã `m4.fraction_concept` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Một phần mấy

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Viết thương của phép chia $8 : 7$ dưới dạng phân số. | 8/7 |  |
| 1 · làm quen | Chọn dấu thích hợp: $\frac{1}{2} \;\square\; \frac{8}{2}$ A. <  B. >  C. = | < |  |
| 2 · cơ bản | Một cái bánh chia thành 6 phần bằng nhau, đã ăn 3 phần. Viết phân số chỉ phần bánh đã ăn. | 1/2 |  |
| 2 · cơ bản | Chọn dấu thích hợp: $\frac{2}{3} \;\square\; \frac{8}{2}$ A. <  B. >  C. = | < |  |
| 3 · nâng cao | Viết thương của phép chia $2 : 10$ dưới dạng phân số. | 1/5 |  |
| 3 · nâng cao | Một cái bánh chia thành 7 phần bằng nhau, đã ăn 4 phần. Viết phân số chỉ phần bánh đã ăn. | 4/7 |  |

### Rút gọn phân số

Mã `m4.fraction_simplify` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Phân số – khái niệm, tính chất cơ bản, quy đồng, so sánh

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Rút gọn phân số: $\dfrac{4}{6}$ | 2/3 |  |
| 1 · làm quen | Rút gọn phân số: $\dfrac{3}{6}$ | 1/2 |  |
| 2 · cơ bản | Rút gọn phân số: $\dfrac{63}{90}$ | 7/10 |  |
| 2 · cơ bản | Rút gọn phân số: $\dfrac{35}{55}$ | 7/11 |  |
| 3 · nâng cao | Rút gọn phân số: $\dfrac{99}{117}$ | 11/13 |  |
| 3 · nâng cao | Rút gọn phân số: $\dfrac{154}{105}$ | 22/15 |  |

### Cộng, trừ phân số

Mã `m4.fraction_add_sub` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Rút gọn phân số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $\frac{3}{4} + \frac{5}{8}$ | 11/8 |  |
| 1 · làm quen | Tính: $\frac{1}{10} + \frac{7}{10}$ | 4/5 |  |
| 2 · cơ bản | Tính: $\frac{2}{3} - \frac{1}{2}$ | 1/6 |  |
| 2 · cơ bản | Tính: $\frac{1}{2} - \frac{1}{4}$ | 1/4 |  |
| 3 · nâng cao | Tính: $\frac{2}{5} - \frac{3}{8}$ | 1/40 |  |
| 3 · nâng cao | Tính: $\frac{1}{5} + \frac{2}{7}$ | 17/35 |  |

### Nhân, chia phân số

Mã `m4.fraction_mul_div` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Rút gọn phân số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $\frac{1}{2} \times \frac{7}{8}$ | 7/16 |  |
| 1 · làm quen | Tính: $\frac{1}{2} : \frac{3}{4}$ | 2/3 |  |
| 2 · cơ bản | Tính: $\frac{1}{2} \times \frac{1}{12}$ | 1/24 |  |
| 2 · cơ bản | Tính: $\frac{4}{5} \times \frac{1}{5}$ | 4/25 |  |
| 3 · nâng cao | Tính: $\frac{5}{7} : \frac{3}{4}$ | 20/21 |  |
| 3 · nâng cao | Tính: $\frac{2}{3} : \frac{1}{4}$ | 8/3 |  |

### Tìm phân số của một số

Mã `m4.fraction_of_number` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Phân số – khái niệm, tính chất cơ bản, quy đồng, so sánh

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Lớp có 14 học sinh, trong đó $\frac{4}{7}$ số học sinh là nữ. Lớp có bao nhiêu học sinh nữ? | 8 |  |
| 1 · làm quen | Lớp có 20 học sinh, trong đó $\frac{3}{5}$ số học sinh là nữ. Lớp có bao nhiêu học sinh nữ? | 12 |  |
| 2 · cơ bản | Tìm $\frac{3}{5}$ của $35$. | 21 |  |
| 2 · cơ bản | Lớp có 96 học sinh, trong đó $\frac{1}{8}$ số học sinh là nữ. Lớp có bao nhiêu học sinh nữ? | 12 |  |
| 3 · nâng cao | Tìm $\frac{1}{5}$ của $10$. | 2 |  |
| 3 · nâng cao | Tìm $\frac{2}{3}$ của $24$. | 16 |  |

## Lớp 5

### Phân số thập phân. Hỗn số. Cộng, trừ phân số khác mẫu

Mã `m5.fraction_review` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Cộng, trừ phân số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Viết phân số thập phân $\frac{140}{1000}$ dưới dạng số thập phân. | 0,14 |  |
| 1 · làm quen | Điền số thích hợp: $\frac{3}{4} = \frac{\square}{100}$ | 75 |  |
| 2 · cơ bản | Tính: $\frac{3}{4} + \frac{1}{6}$ (viết kết quả là phân số tối giản) | 11/12 |  |
| 2 · cơ bản | Tính: $\frac{2}{4} + \frac{6}{8}$ (viết kết quả là phân số tối giản) | 5/4 |  |
| 3 · nâng cao | Tính: $\frac{1}{5} + \frac{3}{9}$ (viết kết quả là phân số tối giản) | 8/15 |  |
| 3 · nâng cao | Chuyển hỗn số $7\frac{4}{5}$ thành phân số. | 39/5 |  |

### Số thập phân – đọc, viết, so sánh, làm tròn. Viết số đo dưới dạng số thập phân

Mã `m5.decimal_concept` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Phân số thập phân. Hỗn số. Cộng, trừ phân số khác mẫu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Chọn dấu thích hợp: $98{,}23 \;\square\; 98{,}23$ A. <  B. >  C. = | = |  |
| 1 · làm quen | Làm tròn số $61{,}61$ đến số tự nhiên gần nhất. | 62 |  |
| 2 · cơ bản | Viết số đo dưới dạng số thập phân: $13\,\text{m}\;86\,\text{cm} = \square\,\text{m}$ | 13,86 |  |
| 2 · cơ bản | Viết số đo dưới dạng số thập phân: $1\,\text{m}\;89\,\text{cm} = \square\,\text{m}$ | 1,89 |  |
| 3 · nâng cao | Viết số đo dưới dạng số thập phân: $9\,\text{kg}\;972\,\text{g} = \square\,\text{kg}$ | 9,972 |  |
| 3 · nâng cao | Chọn dấu thích hợp: $25{,}83 \;\square\; 25{,}831$ A. <  B. >  C. = | < |  |

### Ki-lô-mét vuông, héc-ta. Các đơn vị đo diện tích

Mã `m5.area_units` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Yến, tạ, tấn. Mét vuông. Giây, thế kỉ

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Điền số thích hợp: $3\,\text{km}^2 = \square\,\text{ha}$ | 300 |  |
| 1 · làm quen | Điền số thích hợp: $9\,\text{m}^2 = \square\,\text{dm}^2$ | 900 |  |
| 2 · cơ bản | Điền số thích hợp: $600\,\text{ha} = \square\,\text{km}^2$ | 6 |  |
| 2 · cơ bản | Điền số thích hợp: $8\,\text{m}^2 = \square\,\text{dm}^2$ | 800 |  |
| 3 · nâng cao | Điền số thích hợp: $4\,\text{km}^2 = \square\,\text{ha}$ | 400 |  |
| 3 · nâng cao | Điền số thích hợp: $3\,\text{km}^2 = \square\,\text{m}^2$ | 3000000 |  |

### Cộng, trừ số thập phân

Mã `m5.decimal_add_sub` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Số thập phân – đọc, viết, so sánh, làm tròn. Viết số đo dưới dạng số thập phân

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $45{,}6 - 41{,}5$ | 4,1 |  |
| 1 · làm quen | Tính: $39{,}2 + 41{,}8$ | 81 |  |
| 2 · cơ bản | Tính: $317{,}4 - 129{,}37$ | 188,03 |  |
| 2 · cơ bản | Tính: $373{,}99 - 181{,}7$ | 192,29 |  |
| 3 · nâng cao | Tính: $428{,}4 - 299{,}67$ | 128,73 |  |
| 3 · nâng cao | Tính: $468{,}95 + 344{,}44$ | 813,39 |  |

### Nhân, chia số thập phân

Mã `m5.decimal_mul_div` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Cộng, trừ số thập phân, Nhân, chia với số có một, hai chữ số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $38{,}1 \times 4$ | 152,4 |  |
| 1 · làm quen | Tính: $27{,}5 \times 8$ | 220 |  |
| 2 · cơ bản | Tính: $16{,}3 \times 3{,}4$ | 55,42 |  |
| 2 · cơ bản | Tính: $5{,}3 \times 7{,}6$ | 40,28 |  |
| 3 · nâng cao | Tính: $7{,}925 : 0{,}25$ | 31,7 |  |
| 3 · nâng cao | Tính: $86{,}4 : 9$ | 9,6 |  |

### Nhân, chia số thập phân với 10; 100; 1 000 hoặc 0,1; 0,01; 0,001

Mã `m5.decimal_shift` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Số thập phân – đọc, viết, so sánh, làm tròn. Viết số đo dưới dạng số thập phân

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $86{,}378 \times 0{,}01$ | 0,86378 |  |
| 1 · làm quen | Tính: $746{,}96 \times 10$ | 7469,6 |  |
| 2 · cơ bản | Tính: $3567{,}7 \times 10$ | 35677 |  |
| 2 · cơ bản | Tính: $8277{,}6 \times 0{,}01$ | 82,776 |  |
| 3 · nâng cao | Tính: $318{,}74 \times 0{,}01$ | 3,1874 |  |
| 3 · nâng cao | Tính: $4241{,}2 \times 1000$ | 4241200 |  |

### Diện tích hình tam giác, hình thang

Mã `m5.area_triangle_trapezoid` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Nhân, chia số thập phân

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Hình thang $ABCD$ có hai đáy $DC = 20$ cm và $AB = 4$ cm, chiều cao $AH = 3$ cm. Tính diện tích (đơn vị cm²). | 36 |  |
| 1 · làm quen | Hình thang $ABCD$ có hai đáy $DC = 17$ cm và $AB = 5$ cm, chiều cao $AH = 7$ cm. Tính diện tích (đơn vị cm²). | 77 |  |
| 2 · cơ bản | Hình tam giác $ABC$ có độ dài đáy $BC = 11{,}3$ cm và chiều cao $AH = 6{,}4$ cm. Tính diện tích (đơn vị cm²). | 36,16 |  |
| 2 · cơ bản | Hình tam giác $ABC$ có độ dài đáy $BC = 14{,}1$ cm và chiều cao $AH = 10{,}4$ cm. Tính diện tích (đơn vị cm²). | 73,32 |  |
| 3 · nâng cao | Hình thang $ABCD$ có hai đáy $DC = 13{,}4$ cm và $AB = 8{,}9$ cm, chiều cao $AH = 6{,}9$ cm. Tính diện tích (đơn vị cm²). | 76,935 |  |
| 3 · nâng cao | Hình tam giác $ABC$ có độ dài đáy $BC = 2{,}9$ cm và chiều cao $AH = 4{,}2$ cm. Tính diện tích (đơn vị cm²). | 6,09 |  |

### Đường tròn. Chu vi và diện tích hình tròn

Mã `m5.circle` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Nhân, chia số thập phân

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính chu vi hình tròn có bán kính $18$ cm (lấy $\pi = 3{,}14$). | 113,04 |  |
| 1 · làm quen | Tính diện tích hình tròn có bán kính $1$ cm (lấy $\pi = 3{,}14$), đơn vị cm². | 3,14 |  |
| 2 · cơ bản | Tính chu vi hình tròn có bán kính $12$ cm (lấy $\pi = 3{,}14$). | 75,36 |  |
| 2 · cơ bản | Tính chu vi hình tròn có đường kính $8{,}8$ cm (lấy $\pi = 3{,}14$). | 27,632 |  |
| 3 · nâng cao | Tính chu vi hình tròn có đường kính $20{,}6$ cm (lấy $\pi = 3{,}14$). | 64,684 |  |
| 3 · nâng cao | Tính diện tích hình tròn có bán kính $6{,}6$ cm (lấy $\pi = 3{,}14$), đơn vị cm². | 136,7784 |  |

### Tỉ số. Tỉ lệ bản đồ

Mã `m5.ratio_scale` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Rút gọn phân số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Trên bản đồ tỉ lệ $1 : 1\,000\,000$, quãng đường thật dài 20\,000 m. Trên bản đồ dài bao nhiêu xăng-ti-mét? | 2 |  |
| 1 · làm quen | Viết tỉ số của $9$ và $3$ dưới dạng phân số tối giản. | 3 |  |
| 2 · cơ bản | Trên bản đồ tỉ lệ $1 : 100\,000$, một đoạn dài 14 cm. Độ dài thật là bao nhiêu mét? | 14000 |  |
| 2 · cơ bản | Viết tỉ số của $7$ và $5$ dưới dạng phân số tối giản. | 7/5 |  |
| 3 · nâng cao | Trên bản đồ tỉ lệ $1 : 10\,000$, một đoạn dài 5 cm. Độ dài thật là bao nhiêu mét? | 500 |  |
| 3 · nâng cao | Viết tỉ số của $14$ và $16$ dưới dạng phân số tối giản. | 7/8 |  |

### Tìm hai số khi biết tổng (hiệu) và tỉ số

Mã `m5.sum_diff_ratio` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Tỉ số. Tỉ lệ bản đồ

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tổng của hai số là 87. Tỉ số của số bé và số lớn là $\frac{1}{2}$. Tìm số lớn. | 58 |  |
| 1 · làm quen | Tổng của hai số là 286. Tỉ số của số bé và số lớn là $\frac{4}{7}$. Tìm số bé. | 104 |  |
| 2 · cơ bản | Tổng của hai số là 216. Tỉ số của số bé và số lớn là $\frac{3}{6}$. Tìm số bé. | 72 |  |
| 2 · cơ bản | Hiệu của hai số là 7. Tỉ số của số bé và số lớn là $\frac{5}{6}$. Tìm số lớn. | 42 |  |
| 3 · nâng cao | Hiệu của hai số là 60. Tỉ số của số bé và số lớn là $\frac{3}{7}$. Tìm số bé. | 45 |  |
| 3 · nâng cao | Hiệu của hai số là 13. Tỉ số của số bé và số lớn là $\frac{8}{9}$. Tìm số lớn. | 117 |  |

### Tỉ số phần trăm. Tìm giá trị phần trăm của một số

Mã `m5.percent` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Nhân, chia số thập phân, Nhân, chia phân số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tìm $50\%$ của $160$. | 80 |  |
| 1 · làm quen | Tìm $20\%$ của $280$. | 56 |  |
| 2 · cơ bản | Tìm tỉ số phần trăm của $7$ và $25$. | 28 |  |
| 2 · cơ bản | Tìm tỉ số phần trăm của $364$ và $400$. | 91 |  |
| 3 · nâng cao | Một món đồ giá $130\,000$ đồng được giảm giá $5\%$. Hỏi giá sau khi giảm là bao nhiêu đồng? | 123500 |  |
| 3 · nâng cao | Một món đồ giá $780\,000$ đồng được giảm giá $30\%$. Hỏi giá sau khi giảm là bao nhiêu đồng? | 546000 |  |

### Thể tích. Xăng-ti-mét khối, đề-xi-mét khối, mét khối

Mã `m5.volume_units` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Ki-lô-mét vuông, héc-ta. Các đơn vị đo diện tích

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Điền số thích hợp: $6\,\text{m}^3 = \square\,\text{dm}^3$ | 6000 |  |
| 1 · làm quen | Điền số thích hợp: $5000\,\text{dm}^3 = \square\,\text{m}^3$ | 5 |  |
| 2 · cơ bản | Điền số thích hợp: $5\,\text{m}^3 = \square\,\text{dm}^3$ | 5000 |  |
| 2 · cơ bản | Điền số thích hợp: $8000\,\text{cm}^3 = \square\,\text{dm}^3$ | 8 |  |
| 3 · nâng cao | Điền số thích hợp: $3\,\text{dm}^3 = \square\,\text{cm}^3$ | 3000 |  |
| 3 · nâng cao | Điền số thích hợp: $8000\,\text{cm}^3 = \square\,\text{dm}^3$ | 8 |  |

### Diện tích xung quanh, toàn phần và thể tích hình hộp chữ nhật, hình lập phương

Mã `m5.box_area_volume` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Thể tích. Xăng-ti-mét khối, đề-xi-mét khối, mét khối

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Hình hộp chữ nhật có chiều dài 13 cm, chiều rộng 7 cm, chiều cao 2 cm. Tính diện tích xung quanh (cm²). | 80 |  |
| 1 · làm quen | Hình hộp chữ nhật có chiều dài 12 cm, chiều rộng 6 cm, chiều cao 4 cm. Tính diện tích xung quanh (cm²). | 144 |  |
| 2 · cơ bản | Hình hộp chữ nhật có chiều dài 14 cm, chiều rộng 10 cm, chiều cao 5 cm. Tính diện tích toàn phần (cm²). | 520 |  |
| 2 · cơ bản | Hình hộp chữ nhật có chiều dài 11 cm, chiều rộng 3 cm, chiều cao 10 cm. Tính thể tích (cm³). | 330 |  |
| 3 · nâng cao | Hình hộp chữ nhật có chiều dài 13 cm, chiều rộng 12 cm, chiều cao 6 cm. Tính diện tích toàn phần (cm²). | 612 |  |
| 3 · nâng cao | Hình hộp chữ nhật có chiều dài 4 cm, chiều rộng 8 cm, chiều cao 3 cm. Tính thể tích (cm³). | 96 |  |

### Số đo thời gian – đổi đơn vị, cộng, trừ, nhân, chia

Mã `m5.time_units` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Yến, tạ, tấn. Mét vuông. Giây, thế kỉ

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Điền số thích hợp: $5\,\text{ngày} = \square\,\text{giờ}$ | 120 |  |
| 1 · làm quen | Tính: 3 giờ 36 phút + 3 giờ 41 phút = … giờ … phút. Số phút trong kết quả là bao nhiêu? | 17 |  |
| 2 · cơ bản | Mỗi ngày Lan đọc sách 11 phút. Trong 5 ngày Lan đọc bao nhiêu phút? | 55 |  |
| 2 · cơ bản | Tính: 4 giờ 39 phút + 4 giờ 45 phút = … giờ … phút. Số phút trong kết quả là bao nhiêu? | 24 |  |
| 3 · nâng cao | Điền số thích hợp: $4\,\text{ngày} = \square\,\text{giờ}$ | 96 |  |
| 3 · nâng cao | Điền số thích hợp: $0{,}75\,\text{giờ} = \square\,\text{phút}$ | 45 |  |

### Vận tốc, quãng đường, thời gian của chuyển động đều

Mã `m5.motion` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Nhân, chia số thập phân, Số đo thời gian – đổi đơn vị, cộng, trừ, nhân, chia

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một người đi được 88 km với vận tốc 44 km/giờ. Tính thời gian đi (giờ). | 2 |  |
| 1 · làm quen | Một ô tô đi quãng đường 33 km trong $3$ giờ. Tính vận tốc của ô tô (km/giờ). | 11 |  |
| 2 · cơ bản | Một ô tô đi quãng đường 130 km trong $2{,}5$ giờ. Tính vận tốc của ô tô (km/giờ). | 52 |  |
| 2 · cơ bản | Một ô tô đi quãng đường 148 km trong $4$ giờ. Tính vận tốc của ô tô (km/giờ). | 37 |  |
| 3 · nâng cao | Một người đi được 24 km với vận tốc 24 km/giờ. Tính thời gian đi (giờ). | 1 |  |
| 3 · nâng cao | Một người đi được 90 km với vận tốc 60 km/giờ. Tính thời gian đi (giờ). | 1,5 |  |

### Biểu đồ hình quạt tròn. Tỉ số số lần lặp lại một sự kiện

Mã `m5.pie_chart_freq` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Tỉ số phần trăm. Tìm giá trị phần trăm của một số, Dãy số liệu. Biểu đồ cột. Số lần xuất hiện của một sự kiện

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tung xúc xắc 36 lần, có 10 lần xuất hiện mặt 6 chấm. Viết tỉ số của số lần xuất hiện mặt 6 chấm và tổng số lần tung dưới dạng phân số tối giản. | 5/18 |  |
| 1 · làm quen | Tung xúc xắc 36 lần, có 32 lần xuất hiện mặt 6 chấm. Viết tỉ số của số lần xuất hiện mặt 6 chấm và tổng số lần tung dưới dạng phân số tối giản. | 8/9 |  |
| 2 · cơ bản | Biểu đồ hình quạt tròn cho biết 20% trong 20 học sinh của khối thích bóng đá. Có bao nhiêu học sinh thích bóng đá? | 4 |  |
| 2 · cơ bản | Tung xúc xắc 11 lần, có 8 lần xuất hiện mặt 6 chấm. Viết tỉ số của số lần xuất hiện mặt 6 chấm và tổng số lần tung dưới dạng phân số tối giản. | 8/11 |  |
| 3 · nâng cao | Tung xúc xắc 32 lần, có 28 lần xuất hiện mặt 6 chấm. Viết tỉ số của số lần xuất hiện mặt 6 chấm và tổng số lần tung dưới dạng phân số tối giản. | 7/8 |  |
| 3 · nâng cao | Biểu đồ hình quạt tròn cho biết 10% trong 20 học sinh của khối thích bơi. Có bao nhiêu học sinh thích bơi? | 2 |  |

## Lớp 6

### Lũy thừa với số mũ tự nhiên

Mã `m6.powers` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Nhân, chia với số có một, hai chữ số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính giá trị: $4^{4}$ | 256 |  |
| 1 · làm quen | Tính giá trị: $4^{2}$ | 16 |  |
| 2 · cơ bản | Tính giá trị: $2^{3} \cdot 2^{4}$ | 128 |  |
| 2 · cơ bản | Tính giá trị: $3^{5} \cdot 3^{4}$ | 19683 |  |
| 3 · nâng cao | Tính giá trị: $4^{7} : 4^{3} + 4^{2}$ | 272 |  |
| 3 · nâng cao | Tính giá trị: $2^{7} : 2^{2} + 4^{2}$ | 48 |  |

### Ước chung lớn nhất, bội chung nhỏ nhất

Mã `m6.gcd_lcm` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Bảng nhân, bảng chia 3 đến 9

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tìm $\text{ƯCLN}(44, 88)$. | 44 |  |
| 1 · làm quen | Tìm $\text{ƯCLN}(24, 12)$. | 12 |  |
| 2 · cơ bản | Tìm $\text{BCNN}(20, 35)$. | 140 |  |
| 2 · cơ bản | Tìm $\text{BCNN}(6, 27)$. | 54 |  |
| 3 · nâng cao | Tìm $\text{BCNN}(36, 42, 54)$. | 756 |  |
| 3 · nâng cao | Tìm $\text{ƯCLN}(6, 9, 24)$. | 3 |  |

### Phép tính với số nguyên

Mã `m6.integer_ops` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Biểu thức số. Tính giá trị của biểu thức

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $10 - \left(-19\right)$ | 29 |  |
| 1 · làm quen | Tính: $15 + \left(-14\right)$ | 1 |  |
| 2 · cơ bản | Tính: $4 \cdot \left(11 - 9\right)$ | 8 |  |
| 2 · cơ bản | Tính: $5 \cdot 5 + \left(-9\right)$ | 16 |  |
| 3 · nâng cao | Tính: $\left(-18 - 9\right) \cdot 6 + \left(-2\right)$ | -164 |  |
| 3 · nâng cao | Tính: $\left(-10\right) \cdot \left(-6\right) - 5 : \left(-5\right)$ | 61 |  |

### Phép tính với phân số (có số âm)

Mã `m6.fraction_ops` · Học kì 2 · Vững sau ít nhất 8 câu · Cần trước: Phép tính với số nguyên, Cộng, trừ phân số, Nhân, chia phân số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $-\frac{2}{3} + \frac{1}{3}$ | -1/3 |  |
| 1 · làm quen | Tính: $\frac{11}{7} + \left(-\frac{4}{3}\right)$ | 5/21 |  |
| 2 · cơ bản | Tính: $\frac{1}{2} \cdot \left(-\frac{2}{3}\right)$ | -1/3 |  |
| 2 · cơ bản | Tính: $\frac{5}{8} \cdot \frac{7}{5}$ | 7/8 |  |
| 3 · nâng cao | Tính: $-\frac{2}{3} + \left(-\frac{3}{2}\right) \cdot \frac{1}{2}$ | -17/12 |  |
| 3 · nâng cao | Tính: $-\frac{3}{2} + \frac{7}{5} \cdot \frac{1}{2}$ | -4/5 |  |

## Lớp 7

### Phép tính với số hữu tỉ

Mã `m7.rational_ops` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Phép tính với phân số (có số âm), Nhân, chia số thập phân

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $0{,}25 + \left(-3\right)$ | -11/4 |  |
| 1 · làm quen | Tính: $2 + 0{,}5$ | 5/2 |  |
| 2 · cơ bản | Tính: $-1{,}5 \cdot 2{,}4 - \frac{3}{5}$ | -21/5 |  |
| 2 · cơ bản | Tính: $\frac{7}{5} \cdot 0{,}5 - \frac{27}{10}$ | -2 |  |
| 3 · nâng cao | Tính: $\left(0{,}4\right)^2 + 2 : \left(-1\right)$ | -46/25 |  |
| 3 · nâng cao | Tính: $\left(-1\right)^2 + 0{,}4 : \frac{12}{5}$ | 7/6 |  |

### Tỉ lệ thức

Mã `m7.proportion` · Học kì 2 · Vững sau ít nhất 8 câu · Cần trước: Phép tính với số hữu tỉ

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tìm $x$ biết: $\dfrac{x}{14} = \dfrac{15}{7}$ | 30 |  |
| 1 · làm quen | Tìm $x$ biết: $\dfrac{x}{6} = \dfrac{9}{2}$ | 27 |  |
| 2 · cơ bản | Tìm $x$ biết: $\dfrac{15}{x} = \dfrac{3}{11}$ | 55 |  |
| 2 · cơ bản | Tìm $x$ biết: $\dfrac{14}{x} = \dfrac{1}{9}$ | 126 |  |
| 3 · nâng cao | Tìm $x$ biết: $\dfrac{x - 2}{9} = \dfrac{15}{4}$ | 143/4 |  |
| 3 · nâng cao | Tìm $x$ biết: $\dfrac{x + 2}{9} = \dfrac{11}{7}$ | 85/7 |  |

### Căn bậc hai số học

Mã `m7.sqrt_basic` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Lũy thừa với số mũ tự nhiên

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $\sqrt{36}$ | 6 |  |
| 1 · làm quen | Tính: $\sqrt{16}$ | 4 |  |
| 2 · cơ bản | Tính: $\sqrt{25}$ | 5 |  |
| 2 · cơ bản | Tính: $\sqrt{\frac{121}{4}}$ | 11/2 |  |
| 3 · nâng cao | Tính: $\sqrt{0{,}81} \cdot \sqrt{100} - \sqrt{9}$ | 6 |  |
| 3 · nâng cao | Tính: $\sqrt{0{,}04} \cdot \sqrt{900} - \sqrt{\frac{1}{4}}$ | 11/2 |  |

### Giá trị của biểu thức đại số

Mã `m7.evaluate_expression` · Học kì 2 · Vững sau ít nhất 8 câu · Cần trước: Phép tính với số nguyên, Lũy thừa với số mũ tự nhiên

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính giá trị của biểu thức $A = 6 x + 9$ tại $x = 4$. | 33 |  |
| 1 · làm quen | Tính giá trị của biểu thức $A = - 2 x - 2$ tại $x = 1$. | -4 |  |
| 2 · cơ bản | Tính giá trị của biểu thức $A = 3 x^{2} + x$ tại $x = 3$. | 30 |  |
| 2 · cơ bản | Tính giá trị của biểu thức $A = - x^{2} + 2 x + 8$ tại $x = -4$. | -16 |  |
| 3 · nâng cao | Tính giá trị của biểu thức $B = x^{2} - 3 x y + 5 y$ tại $x = 2$, $y = -4$. | 8 |  |
| 3 · nâng cao | Tính giá trị của biểu thức $B = x^{2} - x y - 5 y$ tại $x = -4$, $y = -2$. | 18 |  |

### Cộng, trừ đa thức một biến

Mã `m7.poly_add_sub` · Học kì 2 · Vững sau ít nhất 8 câu · Cần trước: Giá trị của biểu thức đại số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Cho $P(x) = 2 x^{2} + 4 x - 6$ và $Q(x) = 2 x^{2} - 3 x$. Tính $P(x) + Q(x)$. | 4*x**2 + x - 6 |  |
| 1 · làm quen | Cho $P(x) = 2 x^{2} + 7 x + 2$ và $Q(x) = 2 x^{2} - x$. Tính $P(x) + Q(x)$. | 4*x**2 + 6*x + 2 |  |
| 2 · cơ bản | Cho $P(x) = - 5 x^{3} - 4 x - 2$ và $Q(x) = - 3 x^{2} + 6 x + 6$. Tính $P(x) - Q(x)$. | -5*x**3 + 3*x**2 - 10*x - 8 |  |
| 2 · cơ bản | Cho $P(x) = - 4 x^{3} + 4 x^{2} + x - 5$ và $Q(x) = 4 x^{2} - 7 x + 3$. Tính $P(x) - Q(x)$. | -4*x**3 + 8*x - 8 |  |
| 3 · nâng cao | Cho $P(x) = 5 x^{3} - 7 x^{2} - x + 7$ và $Q(x) = - x^{3} + 7 x^{2} + 2 x - 1$. Tính $P(x) - Q(x)$. | 6*x**3 - 14*x**2 - 3*x + 8 |  |
| 3 · nâng cao | Cho $P(x) = 5 x^{3} - 7 x^{2} + 4 x$ và $Q(x) = 3 x^{3} - x^{2} - 4 x - 3$. Tính $P(x) - Q(x)$. | 2*x**3 - 6*x**2 + 8*x + 3 |  |

### Nhân đa thức một biến

Mã `m7.poly_mul` · Học kì 2 · Vững sau ít nhất 8 câu · Cần trước: Cộng, trừ đa thức một biến

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Thực hiện phép nhân: $\left(3 x + 4\right)\left(2 x - 1\right)$ | 6*x**2 + 5*x - 4 |  |
| 1 · làm quen | Thực hiện phép nhân: $\left(2 x + 5\right)\left(- 3 x - 4\right)$ | -6*x**2 - 23*x - 20 |  |
| 2 · cơ bản | Thực hiện phép nhân: $\left(- x - 5\right)\left(x^{2} - 4 x - 4\right)$ | -x**3 - x**2 + 24*x + 20 |  |
| 2 · cơ bản | Thực hiện phép nhân: $\left(3 x - 6\right)\left(x^{2} + 1\right)$ | 3*x**3 - 6*x**2 + 3*x - 6 |  |
| 3 · nâng cao | Thực hiện phép nhân: $\left(x^{2} + 3\right)\left(x^{2} - 2 x + 3\right)$ | x**4 - 2*x**3 + 6*x**2 - 6*x + 9 |  |
| 3 · nâng cao | Thực hiện phép nhân: $\left(x^{2} - 2\right)\left(x^{2} + 2 x - 3\right)$ | x**4 + 2*x**3 - 5*x**2 - 4*x + 6 |  |

## Lớp 8

### Hằng đẳng thức đáng nhớ

Mã `m8.identities` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Nhân đa thức một biến

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Khai triển: $\left(x + 3\right)^{2}$ | x**2 + 6*x + 9 |  |
| 1 · làm quen | Khai triển: $\left(x - 7\right)^{2}$ | x**2 - 14*x + 49 |  |
| 2 · cơ bản | Khai triển: $\left(3 x + 2\right)^{2}$ | 9*x**2 + 12*x + 4 |  |
| 2 · cơ bản | Khai triển: $\left(4 x - 2\right) \left(4 x + 2\right)$ | 16*x**2 - 4 |  |
| 3 · nâng cao | Khai triển: $\left(x - 1\right)^{3}$ | x**3 - 3*x**2 + 3*x - 1 |  |
| 3 · nâng cao | Khai triển: $\left(x + 3\right)^{3}$ | x**3 + 9*x**2 + 27*x + 27 |  |

### Phân tích đa thức thành nhân tử

Mã `m8.factor` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Hằng đẳng thức đáng nhớ, Ước chung lớn nhất, bội chung nhỏ nhất

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Phân tích đa thức thành nhân tử: $6 x^{2} + 54 x$ | 6*x*(x + 9) |  |
| 1 · làm quen | Phân tích đa thức thành nhân tử: $4 x^{2} + 24 x$ | 4*x*(x + 6) |  |
| 2 · cơ bản | Phân tích đa thức thành nhân tử: $x^{2} - 6 x + 9$ | (x - 3)**2 |  |
| 2 · cơ bản | Phân tích đa thức thành nhân tử: $x^{2} - 81$ | (x - 9)*(x + 9) |  |
| 3 · nâng cao | Phân tích đa thức thành nhân tử: $x^{2} + 8 x + 16$ | (x + 4)**2 |  |
| 3 · nâng cao | Phân tích đa thức thành nhân tử: $x^{2} + 6 x - 7$ | (x - 1)*(x + 7) |  |

### Rút gọn phân thức đại số

Mã `m8.rational_expr` · Học kì 2 · Vững sau ít nhất 8 câu · Cần trước: Phân tích đa thức thành nhân tử

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Rút gọn phân thức (với điều kiện xác định): $\dfrac{x^{2} - 36}{x + 6}$ | x - 6 |  |
| 1 · làm quen | Rút gọn phân thức (với điều kiện xác định): $\dfrac{x^{2} - 1}{x + 1}$ | x - 1 |  |
| 2 · cơ bản | Rút gọn phân thức (với điều kiện xác định): $\dfrac{x^{2} - 2 x - 3}{x^{2} - 4 x + 3}$ | (x + 1)/(x - 1) |  |
| 2 · cơ bản | Rút gọn phân thức (với điều kiện xác định): $\dfrac{x^{2} - 11 x + 30}{x^{2} - x - 30}$ | (x - 5)/(x + 5) |  |
| 3 · nâng cao | Rút gọn phân thức (với điều kiện xác định): $\dfrac{4 x^{2} - 144}{x^{2} - 2 x - 24}$ | (4*x + 24)/(x + 4) |  |
| 3 · nâng cao | Rút gọn phân thức (với điều kiện xác định): $\dfrac{3 x^{2} - 27}{x^{2} - x - 6}$ | (3*x + 9)/(x + 2) |  |

### Phương trình bậc nhất một ẩn

Mã `m8.linear_equation` · Học kì 2 · Vững sau ít nhất 8 câu · Cần trước: Phép tính với số hữu tỉ

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Giải phương trình: $8 x + 10 = -54$ | x = -8 |  |
| 1 · làm quen | Giải phương trình: $- 2 x - 18 = -10$ | x = -4 |  |
| 2 · cơ bản | Giải phương trình: $7 x + 18 = 66 - 9 x$ | x = 3 |  |
| 2 · cơ bản | Giải phương trình: $- 6 x - 20 = 8 x + 64$ | x = -6 |  |
| 3 · nâng cao | Giải phương trình: $6 \left(x - 1\right) = 2 x + 1$ | x = 7/4 |  |
| 3 · nâng cao | Giải phương trình: $6 \left(x + 6\right) = - 2 \left(x - 2\right) - 3$ | x = -35/8 |  |

### Định lí Pythagore

Mã `m8.pythagoras` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Căn bậc hai số học

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tam giác $ABC$ vuông tại $A$ có $AB = 9$ cm, $AC = 12$ cm. Tính $BC$ (cm). | 15 |  |
| 1 · làm quen | Tam giác $ABC$ vuông tại $A$ có $AB = 9$ cm, $AC = 12$ cm. Tính $BC$ (cm). | 15 |  |
| 2 · cơ bản | Tam giác $ABC$ vuông tại $A$ có $AB = 3$ cm, $BC = 5$ cm. Tính $AC$ (cm). | 4 |  |
| 2 · cơ bản | Tam giác $ABC$ vuông tại $A$ có $AB = 6$ cm, $BC = 10$ cm. Tính $AC$ (cm). | 8 |  |
| 3 · nâng cao | Tam giác $ABC$ vuông tại $A$ có $AB = 9$ cm, $AC = 7$ cm. Tính $BC$ (cm). | sqrt(130) |  |
| 3 · nâng cao | Tam giác $ABC$ vuông tại $A$ có $AB = 6$ cm, $AC = 1$ cm. Tính $BC$ (cm). | sqrt(37) |  |

## Lớp 9

### Biến đổi biểu thức chứa căn bậc hai

Mã `m9.radicals` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Căn bậc hai số học, Hằng đẳng thức đáng nhớ

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Rút gọn: $\sqrt{50}$ | 5*sqrt(2) |  |
| 1 · làm quen | Rút gọn: $\sqrt{8}$ | 2*sqrt(2) |  |
| 2 · cơ bản | Rút gọn: $3\sqrt{96} + 2\sqrt{54}$ | 18*sqrt(6) |  |
| 2 · cơ bản | Rút gọn: $-3\sqrt{75} - 2\sqrt{27}$ | -21*sqrt(3) |  |
| 3 · nâng cao | Rút gọn: $\dfrac{8}{\sqrt{2}} + \sqrt{32}$ | 8*sqrt(2) |  |
| 3 · nâng cao | Rút gọn: $\dfrac{14}{\sqrt{7}} + \sqrt{112}$ | 6*sqrt(7) |  |

### Hệ hai phương trình bậc nhất hai ẩn

Mã `m9.linear_system` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Phương trình bậc nhất một ẩn

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Giải hệ phương trình: $\begin{cases} - x - 3 y = 19 \\ - x + 3 y = -11 \end{cases}$ | (-4; -5) |  |
| 1 · làm quen | Giải hệ phương trình: $\begin{cases} x + 2 y = 5 \\ 3 x - 2 y = -17 \end{cases}$ | (-3; 4) |  |
| 2 · cơ bản | Giải hệ phương trình: $\begin{cases} - 3 x - 2 y = 18 \\ - 2 x - 3 y = 17 \end{cases}$ | (-4; -3) |  |
| 2 · cơ bản | Giải hệ phương trình: $\begin{cases} - 2 x - 4 y = -26 \\ x - 3 y = -12 \end{cases}$ | (3; 5) |  |
| 3 · nâng cao | Giải hệ phương trình: $\begin{cases} 6 x - 5 y = 8 \\ 4 x + 6 y = -32 \end{cases}$ | (-2; -4) |  |
| 3 · nâng cao | Giải hệ phương trình: $\begin{cases} 5 x - 5 y = -45 \\ 2 x - 7 y = -38 \end{cases}$ | (-5; 4) |  |

### Bất phương trình bậc nhất một ẩn

Mã `m9.linear_inequality` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Phương trình bậc nhất một ẩn

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Giải bất phương trình: $7 x - 8 < 2$ | x < 10/7 |  |
| 1 · làm quen | Giải bất phương trình: $9 x - 7 \le -1$ | x <= 2/3 |  |
| 2 · cơ bản | Giải bất phương trình: $6 - 7 x \le - 3 x - 1$ | x >= 7/4 |  |
| 2 · cơ bản | Giải bất phương trình: $- x > 7 x + 2$ | x < -1/4 |  |
| 3 · nâng cao | Giải bất phương trình: $- 5 x - 7 < -3$ | x > -4/5 |  |
| 3 · nâng cao | Giải bất phương trình: $- 7 x - 10 \le \frac{7}{2}$ | x >= -27/14 |  |

### Phương trình bậc hai một ẩn

Mã `m9.quadratic_equation` · Học kì 2 · Vững sau ít nhất 8 câu · Cần trước: Phân tích đa thức thành nhân tử, Biến đổi biểu thức chứa căn bậc hai

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Giải phương trình: $x^{2} - 25 = 0$ | x = -5; x = 5 |  |
| 1 · làm quen | Giải phương trình: $x^{2} - 121 = 0$ | x = -11; x = 11 |  |
| 2 · cơ bản | Giải phương trình: $2 x^{2} + 12 x + 10 = 0$ | x = -5; x = -1 |  |
| 2 · cơ bản | Giải phương trình: $2 x^{2} + 26 x + 84 = 0$ | x = -7; x = -6 |  |
| 3 · nâng cao | Giải phương trình: $x^{2} - 6 x + 9 = 0$ | x = 3 |  |
| 3 · nâng cao | Giải phương trình: $x^{2} - 4 x + 4 = 0$ | x = 2 |  |

### Định lí Viète

Mã `m9.vieta` · Học kì 2 · Vững sau ít nhất 8 câu · Cần trước: Phương trình bậc hai một ẩn

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Gọi $x_1, x_2$ là hai nghiệm của phương trình $x^{2} + 5 x + 6 = 0$. Không giải phương trình, tính $x_1 x_2$. | 6 |  |
| 1 · làm quen | Gọi $x_1, x_2$ là hai nghiệm của phương trình $x^{2} + 6 x - 16 = 0$. Không giải phương trình, tính $x_1 x_2$. | -16 |  |
| 2 · cơ bản | Gọi $x_1, x_2$ là hai nghiệm của phương trình $x^{2} - 7 x + 12 = 0$. Không giải phương trình, tính $x_1^2 + x_2^2$. | 25 |  |
| 2 · cơ bản | Gọi $x_1, x_2$ là hai nghiệm của phương trình $x^{2} + 5 x - 24 = 0$. Không giải phương trình, tính $x_1^2 + x_2^2$. | 73 |  |
| 3 · nâng cao | Gọi $x_1, x_2$ là hai nghiệm của phương trình $x^{2} + 5 x - 24 = 0$. Không giải phương trình, tính $\dfrac{1}{x_1} + \dfrac{1}{x_2}$. | 5/24 |  |
| 3 · nâng cao | Gọi $x_1, x_2$ là hai nghiệm của phương trình $x^{2} + 2 x - 24 = 0$. Không giải phương trình, tính $x_1^3 + x_2^3$. | -152 |  |

## Lớp 10

### Hàm số bậc hai, đỉnh của parabol

Mã `m10.parabola_vertex` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Phương trình bậc hai một ẩn

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tìm tọa độ đỉnh $I$ của parabol $y = x^{2} - 2 x - 3$. | (1; -4) |  |
| 1 · làm quen | Tìm tọa độ đỉnh $I$ của parabol $y = x^{2} - 10 x + 23$. | (5; -2) |  |
| 2 · cơ bản | Tìm tọa độ đỉnh $I$ của parabol $y = x^{2} - 2 x + 2$. | (1; 1) |  |
| 2 · cơ bản | Tìm tọa độ đỉnh $I$ của parabol $y = x^{2} + 2 x - 8$. | (-1; -9) |  |
| 3 · nâng cao | Tìm tọa độ đỉnh $I$ của parabol $y = 2 x^{2} - 8 x + 11$. | (2; 3) |  |
| 3 · nâng cao | Tìm tọa độ đỉnh $I$ của parabol $y = - 2 x^{2} + 2 x + \frac{13}{2}$. | (1/2; 7) |  |

### Dấu của tam thức bậc hai, bất phương trình bậc hai

Mã `m10.quadratic_inequality` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Phương trình bậc hai một ẩn, Bất phương trình bậc nhất một ẩn

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Giải bất phương trình: $x^{2} + 5 x - 6 \ge 0$ | x <= -6 hoặc x >= 1 |  |
| 1 · làm quen | Giải bất phương trình: $x^{2} - 3 x - 10 \le 0$ | -2 <= x <= 5 |  |
| 2 · cơ bản | Giải bất phương trình: $- x^{2} - 3 x > 0$ | -3 < x < 0 |  |
| 2 · cơ bản | Giải bất phương trình: $2 x^{2} - 14 x + 24 \ge 0$ | x <= 3 hoặc x >= 4 |  |
| 3 · nâng cao | Giải bất phương trình: $x^{2} + 2 x + 9 \le 0$ | vô nghiệm |  |
| 3 · nâng cao | Giải bất phương trình: $- 2 x^{2} + 4 x + 6 < 0$ | x < -1 hoặc x > 3 |  |

### Tích vô hướng của hai vectơ

Mã `m10.dot_product` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Phép tính với số nguyên

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Cho $\vec a = (-3; 2)$, $\vec b = (4; -5)$. Tính $\vec a \cdot \vec b$. | -22 |  |
| 1 · làm quen | Cho $\vec a = (-5; 4)$, $\vec b = (0; 0)$. Tính $\vec a \cdot \vec b$. | 0 |  |
| 2 · cơ bản | Cho $\|\vec a\| = 5$, $\|\vec b\| = 2$ và góc giữa hai vectơ bằng $45^\circ$. Tính $\vec a \cdot \vec b$. | 5*sqrt(2) |  |
| 2 · cơ bản | Cho $\|\vec a\| = 4$, $\|\vec b\| = 2$ và góc giữa hai vectơ bằng $30^\circ$. Tính $\vec a \cdot \vec b$. | 4*sqrt(3) |  |
| 3 · nâng cao | Cho $\vec a = (6; -3)$, $\vec b = (-5; -2)$. Tính $(\vec a + \vec b) \cdot (\vec a - \vec b)$. | 16 |  |
| 3 · nâng cao | Cho $\vec a = (0; 3)$, $\vec b = (5; 6)$. Tính $(\vec a + \vec b) \cdot (\vec a - \vec b)$. | -52 |  |

### Hoán vị, chỉnh hợp, tổ hợp

Mã `m10.counting` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Nhân, chia với số có một, hai chữ số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Có bao nhiêu cách xếp $6$ bạn học sinh ngồi vào một hàng ghế có $6$ chỗ? | 720 |  |
| 1 · làm quen | Có bao nhiêu cách xếp $3$ bạn học sinh ngồi vào một hàng ghế có $3$ chỗ? | 6 |  |
| 2 · cơ bản | Lớp có $11$ bạn. Có bao nhiêu cách chọn ra lớp trưởng, lớp phó và thủ quỹ (mỗi bạn giữ nhiều nhất một chức vụ)? | 990 |  |
| 2 · cơ bản | Lớp có $6$ bạn. Có bao nhiêu cách chọn ra lớp trưởng, lớp phó và thủ quỹ (mỗi bạn giữ nhiều nhất một chức vụ)? | 120 |  |
| 3 · nâng cao | Một nhóm có $9$ bạn nam và $7$ bạn nữ. Có bao nhiêu cách chọn $2$ bạn nam và $1$ bạn nữ? | 252 |  |
| 3 · nâng cao | Một nhóm có $9$ bạn nam và $4$ bạn nữ. Có bao nhiêu cách chọn $2$ bạn nam và $3$ bạn nữ? | 144 |  |

### Nhị thức Newton

Mã `m10.binomial` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Hoán vị, chỉnh hợp, tổ hợp, Hằng đẳng thức đáng nhớ

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tìm hệ số của $x$ trong khai triển $\left(x + 1\right)^{5}$. | 5 |  |
| 1 · làm quen | Tìm hệ số của $x^{4}$ trong khai triển $\left(x + 1\right)^{5}$. | 5 |  |
| 2 · cơ bản | Tìm hệ số của $x^{5}$ trong khai triển $\left(x + 2\right)^{6}$. | 12 |  |
| 2 · cơ bản | Tìm hệ số của $x^{3}$ trong khai triển $\left(3 x + 1\right)^{4}$. | 108 |  |
| 3 · nâng cao | Tìm số hạng không chứa $x$ trong khai triển $\left(x - \frac{1}{x}\right)^{6}$. | -20 |  |
| 3 · nâng cao | Tìm số hạng không chứa $x$ trong khai triển $\left(x - \frac{1}{x}\right)^{6}$. | -20 |  |

### Xác suất cổ điển

Mã `m10.probability` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Hoán vị, chỉnh hợp, tổ hợp, Rút gọn phân số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Gieo một con xúc xắc cân đối. Tính xác suất để số chấm là số chẵn. | 1/2 |  |
| 1 · làm quen | Gieo một con xúc xắc cân đối. Tính xác suất để số chấm là số chẵn. | 1/2 |  |
| 2 · cơ bản | Gieo hai con xúc xắc cân đối. Tính xác suất để tổng số chấm bằng 5. | 1/9 |  |
| 2 · cơ bản | Gieo hai con xúc xắc cân đối. Tính xác suất để tổng số chấm bằng 5. | 1/9 |  |
| 3 · nâng cao | Một hộp có $4$ quả bóng đỏ và $6$ quả bóng xanh. Lấy ngẫu nhiên $2$ quả. Tính xác suất để có đúng một quả màu đỏ. | 8/15 |  |
| 3 · nâng cao | Một hộp có $3$ quả bóng đỏ và $5$ quả bóng xanh. Lấy ngẫu nhiên $2$ quả. Tính xác suất để cả hai quả đều màu đỏ. | 3/28 |  |

## Lớp 11

### Giá trị lượng giác của góc lượng giác

Mã `m11.trig_values` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Định lí Pythagore

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $\cos 30^\circ$ | sqrt(3)/2 |  |
| 1 · làm quen | Tính: $\sin 0^\circ$ | 0 |  |
| 2 · cơ bản | Tính: $\sin \frac{\pi}{3}$ | sqrt(3)/2 |  |
| 2 · cơ bản | Tính: $\cos \frac{7 \pi}{6}$ | -sqrt(3)/2 |  |
| 3 · nâng cao | Tính: $2\sin \frac{5 \pi}{3} + \sin \frac{\pi}{3}$ | -sqrt(3)/2 |  |
| 3 · nâng cao | Tính: $2\tan \frac{7 \pi}{6} + \cos \frac{2 \pi}{3}$ | -1/2 + 2*sqrt(3)/3 |  |

### Cấp số cộng

Mã `m11.arithmetic_seq` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Phương trình bậc nhất một ẩn

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Cấp số cộng $(u_n)$ có $u_1 = 2$ và công sai $d = 3$. Tính $u_{14}$. | 41 |  |
| 1 · làm quen | Cấp số cộng $(u_n)$ có $u_1 = -8$ và công sai $d = -1$. Tính $u_{16}$. | -23 |  |
| 2 · cơ bản | Cấp số cộng $(u_n)$ có $u_1 = 4$ và công sai $d = 6$. Tính tổng $13$ số hạng đầu tiên. | 520 |  |
| 2 · cơ bản | Cấp số cộng $(u_n)$ có $u_1 = 6$ và công sai $d = 3$. Tính tổng $16$ số hạng đầu tiên. | 456 |  |
| 3 · nâng cao | Cấp số cộng $(u_n)$ có $u_{7} = -25$ và $u_{8} = -30$. Tính $u_{11}$. | -45 |  |
| 3 · nâng cao | Cấp số cộng $(u_n)$ có $u_{5} = 10$ và $u_{12} = 24$. Tính $u_{14}$. | 28 |  |

### Cấp số nhân

Mã `m11.geometric_seq` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Lũy thừa với số mũ tự nhiên

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Cấp số nhân $(u_n)$ có $u_1 = 2$ và công bội $q = 3$. Tính $u_{7}$. | 1458 |  |
| 1 · làm quen | Cấp số nhân $(u_n)$ có $u_1 = -3$ và công bội $q = 3$. Tính $u_{6}$. | -729 |  |
| 2 · cơ bản | Cấp số nhân $(u_n)$ có $u_1 = -5$ và công bội $q = 3$. Tính tổng $4$ số hạng đầu tiên. | -200 |  |
| 2 · cơ bản | Cấp số nhân $(u_n)$ có $u_1 = -5$ và công bội $q = -2$. Tính tổng $3$ số hạng đầu tiên. | -15 |  |
| 3 · nâng cao | Cấp số nhân $(u_n)$ có $u_1 = -4$ và $u_4 = -32$. Tính $u_{7}$. | -256 |  |
| 3 · nâng cao | Cấp số nhân $(u_n)$ có $u_1 = -1$ và $u_4 = 8$. Tính $u_{7}$. | -64 |  |

### Lũy thừa và lôgarit

Mã `m11.exp_log` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Lũy thừa với số mũ tự nhiên

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $\log_{5} 125$ | 3 |  |
| 1 · làm quen | Tính: $\log_{3} 9$ | 2 |  |
| 2 · cơ bản | Tính: $\log_{6} 12 + \log_{6} 18$ | 3 |  |
| 2 · cơ bản | Tính: $\log_{3} 3 + \log_{3} 3$ | 2 |  |
| 3 · nâng cao | Giải phương trình: $\log_2\left(x + 4\right) = 5$ | 28 |  |
| 3 · nâng cao | Giải phương trình: $2^{x + 2} = 16$ | 2 |  |

### Giới hạn của hàm số

Mã `m11.limits` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Rút gọn phân thức đại số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $\displaystyle\lim_{x \to 4} \left(x^{2} + 3 x - 2\right)$ | 26 |  |
| 1 · làm quen | Tính: $\displaystyle\lim_{x \to 5} \left(3 x^{2} - 5 x + 5\right)$ | 55 |  |
| 2 · cơ bản | Tính: $\displaystyle\lim_{x \to -5} \dfrac{x^{2} + 8 x + 15}{x + 5}$ | -2 |  |
| 2 · cơ bản | Tính: $\displaystyle\lim_{x \to 2} \dfrac{x^{2} - 3 x + 2}{x - 2}$ | 1 |  |
| 3 · nâng cao | Tính: $\displaystyle\lim_{x \to +\infty} \dfrac{4 x^{2} - 4 x + 2}{x^{2} + 4}$ | 4 |  |
| 3 · nâng cao | Tính: $\displaystyle\lim_{x \to +\infty} \dfrac{3 x^{2} + 3 x - 3}{2 x^{2} + 4}$ | 3/2 |  |

### Đạo hàm

Mã `m11.derivative` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Giới hạn của hàm số, Nhân đa thức một biến

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính đạo hàm của hàm số $y = - 5 x^{3} - x^{2} - x + 7$. | -15*x**2 - 2*x - 1 |  |
| 1 · làm quen | Tính đạo hàm của hàm số $y = 2 x^{3} + 6 x^{2} - 4 x + 6$. | 6*x**2 + 12*x - 4 |  |
| 2 · cơ bản | Tính đạo hàm của hàm số $y = \left(x - 2\right)\left(x^{2} - 5\right)$. | 3*x**2 - 4*x - 5 |  |
| 2 · cơ bản | Tính đạo hàm của hàm số $y = \left(2 x + 5\right)\left(x^{2} + 4\right)$. | 6*x**2 + 10*x + 8 |  |
| 3 · nâng cao | Cho $f(x) = \dfrac{x^{2} - 3}{x + 4}$. Tính $f'(-3)$. | -12 |  |
| 3 · nâng cao | Cho $f(x) = \dfrac{x^{2} - 3}{x - 2}$. Tính $f'(3)$. | 0 |  |

## Lớp 12

### Cực trị của hàm số

Mã `m12.extrema` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Đạo hàm, Phương trình bậc hai một ẩn

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Hàm số $y = 5 - x^{2}$ đạt cực đại tại $x$ bằng bao nhiêu? | 0 |  |
| 1 · làm quen | Hàm số $y = - x^{2} - 2 x - 3$ đạt cực đại tại $x$ bằng bao nhiêu? | -1 |  |
| 2 · cơ bản | Tìm giá trị cực đại của hàm số $y = - x^{3} + 12 x^{2} - 36 x + 2$. | 2 |  |
| 2 · cơ bản | Tìm giá trị cực đại của hàm số $y = - x^{3} + 15 x^{2} - 63 x - 4$. | -53 |  |
| 3 · nâng cao | Gọi $x_1$ là điểm cực đại, $x_2$ là điểm cực tiểu của hàm số $y = - x^{3} + 9 x^{2} - 24 x - 5$. Tính $f(x_1) - f(x_2)$. | 4 |  |
| 3 · nâng cao | Gọi $x_1$ là điểm cực đại, $x_2$ là điểm cực tiểu của hàm số $y = x^{3} + 9 x^{2} + 24 x - 4$. Tính $f(x_1) - f(x_2)$. | 4 |  |

### Nguyên hàm

Mã `m12.antiderivative` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Đạo hàm

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tìm một nguyên hàm $F(x)$ của hàm số $f(x) = 3 x^{2} + x - 5$. | x**3 + x**2/2 - 5*x |  |
| 1 · làm quen | Tìm một nguyên hàm $F(x)$ của hàm số $f(x) = - 5 x^{2} + x - 4$. | -5*x**3/3 + x**2/2 - 4*x |  |
| 2 · cơ bản | Tìm một nguyên hàm $F(x)$ của hàm số $f(x) = - 3 x + \cos{\left(x \right)} - 7$. | -3*x**2/2 - 7*x + sin(x) |  |
| 2 · cơ bản | Tìm một nguyên hàm $F(x)$ của hàm số $f(x) = - 3 x^{3} - 6 x^{2} - 4 x - 2 \sin{\left(x \right)} + 3$. | -3*x**4/4 - 2*x**3 - 2*x**2 + 3*x + 2*cos(x) |  |
| 3 · nâng cao | Tìm một nguyên hàm $F(x)$ của hàm số $f(x) = 3 x + 7 + \frac{1}{x}$ trên khoảng $(0; +\infty)$. | 3*x**2/2 + 7*x + log(x) |  |
| 3 · nâng cao | Tìm một nguyên hàm $F(x)$ của hàm số $f(x) = - 5 x^{2} + 4 x + 6 + \frac{4}{x}$ trên khoảng $(0; +\infty)$. | -5*x**3/3 + 2*x**2 + 6*x + 4*log(x) |  |

### Tích phân

Mã `m12.integral` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Nguyên hàm

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính tích phân: $\displaystyle\int_{0}^{3} \left(3 - 2 x\right) dx$ | 0 |  |
| 1 · làm quen | Tính tích phân: $\displaystyle\int_{0}^{2} \left(3 x + 6\right) dx$ | 18 |  |
| 2 · cơ bản | Tính tích phân: $\displaystyle\int_{-1}^{0} \left(4 x^{2} + 4 x - 4\right) dx$ | -14/3 |  |
| 2 · cơ bản | Tính tích phân: $\displaystyle\int_{-2}^{0} \left(5 x^{2} - 7 x - 7\right) dx$ | 40/3 |  |
| 3 · nâng cao | Tính tích phân: $\displaystyle\int_{0}^{3} \left(- x^{3} - 4 x^{2} + 4 x - 5\right) dx$ | -213/4 |  |
| 3 · nâng cao | Tính tích phân: $\displaystyle\int_{1}^{4} \left(2 x^{3} + 2 x^{2} + 2 x + 2\right) dx$ | 381/2 |  |

### Khoảng cách giữa hai điểm trong không gian Oxyz

Mã `m12.distance_3d` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Định lí Pythagore, Tích vô hướng của hai vectơ

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Trong không gian $Oxyz$, cho $A(4; 5; -3)$ và $B(6; 2; -9)$. Tính độ dài $AB$. | 7 |  |
| 1 · làm quen | Trong không gian $Oxyz$, cho $A(0; 1; 1)$ và $B(-2; 7; -8)$. Tính độ dài $AB$. | 11 |  |
| 2 · cơ bản | Trong không gian $Oxyz$, cho $A(-4; -5; 2)$ và $B(1; -2; 4)$. Tính độ dài $AB$. | sqrt(38) |  |
| 2 · cơ bản | Trong không gian $Oxyz$, cho $A(3; 3; 2)$ và $B(5; 0; -2)$. Tính độ dài $AB$. | sqrt(29) |  |
| 3 · nâng cao | Trong không gian $Oxyz$, cho $A(5; -5; -3)$ và $B(0; 6; 0)$. Tính độ dài $AB$. | sqrt(155) |  |
| 3 · nâng cao | Trong không gian $Oxyz$, cho $A(-5; -2; 4)$ và $B(-4; 7; 8)$. Tính độ dài $AB$. | 7*sqrt(2) |  |
