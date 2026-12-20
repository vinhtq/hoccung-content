# Học cùng · Toán: kỹ năng và câu hỏi mẫu để thầy cô xem lại

Tạo tự động ngày 20/12/2026 từ mã nguồn (hoccung-backend, `review_export`). 64 kỹ năng, lớp 1–12, 2 câu mẫu cho mỗi độ khó. Đừng sửa file này trực tiếp: góp ý vào file CSV đi kèm.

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

### Cộng, trừ trong phạm vi 10

Mã `m1.add_sub_10` · Học kì 1 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $1 - 1$ | 0 |  |
| 1 · làm quen | Tính: $4 - 2$ | 2 |  |
| 2 · cơ bản | Tính: $6 - 6$ | 0 |  |
| 2 · cơ bản | Tính: $7 + 1$ | 8 |  |
| 3 · nâng cao | Tính: $9 + 0$ | 9 |  |
| 3 · nâng cao | Tính: $10 - 9$ | 1 |  |

### So sánh các số trong phạm vi 100

Mã `m1.compare_100` · Học kì 2 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Chọn dấu thích hợp: $7 \;\square\; 18$ A. <  B. >  C. = | < |  |
| 1 · làm quen | Chọn dấu thích hợp: $12 \;\square\; 9$ A. <  B. >  C. = | > |  |
| 2 · cơ bản | Chọn dấu thích hợp: $9 \;\square\; 81$ A. <  B. >  C. = | < |  |
| 2 · cơ bản | Chọn dấu thích hợp: $64 \;\square\; 90$ A. <  B. >  C. = | < |  |
| 3 · nâng cao | Chọn dấu thích hợp: $84 \;\square\; 89$ A. <  B. >  C. = | < |  |
| 3 · nâng cao | Chọn dấu thích hợp: $80 \;\square\; 80$ A. <  B. >  C. = | = |  |

### Cộng, trừ không nhớ trong phạm vi 100

Mã `m1.add_sub_100_no_carry` · Học kì 2 · Vững sau ít nhất 5 câu · Cần trước: Cộng, trừ trong phạm vi 10

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $40 + 30$ | 70 |  |
| 1 · làm quen | Tính: $10 + 50$ | 60 |  |
| 2 · cơ bản | Tính: $50 + 37$ | 87 |  |
| 2 · cơ bản | Tính: $58 - 1$ | 57 |  |
| 3 · nâng cao | Tính: $51 - 51$ | 0 |  |
| 3 · nâng cao | Tính: $79 - 74$ | 5 |  |

## Lớp 2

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

### Bài toán về nhiều hơn, ít hơn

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

### Phép nhân, phép chia (bảng 2, bảng 5)

Mã `m2.mul_div_2_5` · Học kì 2 · Vững sau ít nhất 5 câu · Cần trước: Cộng, trừ không nhớ trong phạm vi 100

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $5 \times 7$ | 35 |  |
| 1 · làm quen | Tính: $2 \times 5$ | 10 |  |
| 2 · cơ bản | Tính: $20 : 2$ | 10 |  |
| 2 · cơ bản | Tính: $14 : 2$ | 7 |  |
| 3 · nâng cao | Tính: $2 : 2$ | 1 |  |
| 3 · nâng cao | Tính: $2 \times 2$ | 4 |  |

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

## Lớp 3

### Nhân, chia trong bảng (bảng 2 đến bảng 9)

Mã `m3.mul_div_tables` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Phép nhân, phép chia (bảng 2, bảng 5)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $14 : 2$ | 7 |  |
| 1 · làm quen | Tính: $12 : 4$ | 3 |  |
| 2 · cơ bản | Tính: $18 : 6$ | 3 |  |
| 2 · cơ bản | Tính: $48 : 8$ | 6 |  |
| 3 · nâng cao | Tính: $8 \times 4$ | 32 |  |
| 3 · nâng cao | Tính: $2 \times 5$ | 10 |  |

### Nhân số có hai, ba chữ số với số có một chữ số

Mã `m3.mul_by_one_digit` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Nhân, chia trong bảng (bảng 2 đến bảng 9)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $16 \times 4$ | 64 |  |
| 1 · làm quen | Tính: $20 \times 2$ | 40 |  |
| 2 · cơ bản | Tính: $60 \times 4$ | 240 |  |
| 2 · cơ bản | Tính: $86 \times 6$ | 516 |  |
| 3 · nâng cao | Tính: $377 \times 4$ | 1508 |  |
| 3 · nâng cao | Tính: $780 \times 3$ | 2340 |  |

### Chia số có hai, ba chữ số cho số có một chữ số

Mã `m3.div_by_one_digit` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Nhân, chia trong bảng (bảng 2 đến bảng 9)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $60 : 3$ | 20 |  |
| 1 · làm quen | Tính: $32 : 2$ | 16 |  |
| 2 · cơ bản | Tính: $68 : 4$ | 17 |  |
| 2 · cơ bản | Tính: $129 : 3$ | 43 |  |
| 3 · nâng cao | Tính: $472 : 4$ | 118 |  |
| 3 · nâng cao | Tính: $420 : 3$ | 140 |  |

### Tính giá trị của biểu thức (có dấu ngoặc)

Mã `m3.order_of_operations` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Nhân, chia trong bảng (bảng 2 đến bảng 9), Cộng, trừ trong phạm vi 1000

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính giá trị của biểu thức: $24 + 9 \times 7$ | 87 |  |
| 1 · làm quen | Tính giá trị của biểu thức: $39 + 3 \times 5$ | 54 |  |
| 2 · cơ bản | Tính giá trị của biểu thức: $\left(38 + 6\right) \times 5$ | 220 |  |
| 2 · cơ bản | Tính giá trị của biểu thức: $8 \times \left(12 - 9\right)$ | 24 |  |
| 3 · nâng cao | Tính giá trị của biểu thức: $26 \times 2 + 8 \times 9$ | 124 |  |
| 3 · nâng cao | Tính giá trị của biểu thức: $\left(8 + 9\right) \times 9 - 8$ | 145 |  |

## Lớp 4

### Cộng, trừ các số có nhiều chữ số

Mã `m4.add_sub_large` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Cộng, trừ trong phạm vi 1000

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $4781 + 631$ | 5412 |  |
| 1 · làm quen | Tính: $9868 - 6348$ | 3520 |  |
| 2 · cơ bản | Tính: $92\,122 - 33\,191$ | 58931 |  |
| 2 · cơ bản | Tính: $98\,453 - 24\,131$ | 74322 |  |
| 3 · nâng cao | Tính: $459\,878 + 825\,714$ | 1285592 |  |
| 3 · nâng cao | Tính: $529\,321 + 986\,179$ | 1515500 |  |

### Nhân, chia với số có hai chữ số

Mã `m4.mul_div_multi_digit` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Nhân số có hai, ba chữ số với số có một chữ số, Chia số có hai, ba chữ số cho số có một chữ số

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

### Rút gọn phân số

Mã `m4.fraction_simplify` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Nhân, chia trong bảng (bảng 2 đến bảng 9)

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

## Lớp 5

### Cộng, trừ số thập phân

Mã `m5.decimal_add_sub` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Cộng, trừ các số có nhiều chữ số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $45{,}6 - 41{,}5$ | 4,1 |  |
| 1 · làm quen | Tính: $39{,}2 + 41{,}8$ | 81 |  |
| 2 · cơ bản | Tính: $317{,}4 - 129{,}37$ | 188,03 |  |
| 2 · cơ bản | Tính: $373{,}99 - 181{,}7$ | 192,29 |  |
| 3 · nâng cao | Tính: $428{,}4 - 299{,}67$ | 128,73 |  |
| 3 · nâng cao | Tính: $468{,}95 + 344{,}44$ | 813,39 |  |

### Nhân, chia số thập phân

Mã `m5.decimal_mul_div` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Cộng, trừ số thập phân, Nhân, chia với số có hai chữ số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính: $38{,}1 \times 4$ | 152,4 |  |
| 1 · làm quen | Tính: $27{,}5 \times 8$ | 220 |  |
| 2 · cơ bản | Tính: $16{,}3 \times 3{,}4$ | 55,42 |  |
| 2 · cơ bản | Tính: $5{,}3 \times 7{,}6$ | 40,28 |  |
| 3 · nâng cao | Tính: $7{,}925 : 0{,}25$ | 31,7 |  |
| 3 · nâng cao | Tính: $86{,}4 : 9$ | 9,6 |  |

### Tỉ số phần trăm

Mã `m5.percent` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Nhân, chia số thập phân, Nhân, chia phân số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tìm $50\%$ của $160$. | 80 |  |
| 1 · làm quen | Tìm $20\%$ của $280$. | 56 |  |
| 2 · cơ bản | Tìm tỉ số phần trăm của $7$ và $25$. | 28 |  |
| 2 · cơ bản | Tìm tỉ số phần trăm của $364$ và $400$. | 91 |  |
| 3 · nâng cao | Một món đồ giá $130\,000$ đồng được giảm giá $5\%$. Hỏi giá sau khi giảm là bao nhiêu đồng? | 123500 |  |
| 3 · nâng cao | Một món đồ giá $780\,000$ đồng được giảm giá $30\%$. Hỏi giá sau khi giảm là bao nhiêu đồng? | 546000 |  |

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

## Lớp 6

### Lũy thừa với số mũ tự nhiên

Mã `m6.powers` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Nhân, chia với số có hai chữ số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính giá trị: $4^{4}$ | 256 |  |
| 1 · làm quen | Tính giá trị: $4^{2}$ | 16 |  |
| 2 · cơ bản | Tính giá trị: $2^{3} \cdot 2^{4}$ | 128 |  |
| 2 · cơ bản | Tính giá trị: $3^{5} \cdot 3^{4}$ | 19683 |  |
| 3 · nâng cao | Tính giá trị: $4^{7} : 4^{3} + 4^{2}$ | 272 |  |
| 3 · nâng cao | Tính giá trị: $2^{7} : 2^{2} + 4^{2}$ | 48 |  |

### Ước chung lớn nhất, bội chung nhỏ nhất

Mã `m6.gcd_lcm` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Nhân, chia trong bảng (bảng 2 đến bảng 9)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tìm $\text{ƯCLN}(44, 88)$. | 44 |  |
| 1 · làm quen | Tìm $\text{ƯCLN}(24, 12)$. | 12 |  |
| 2 · cơ bản | Tìm $\text{BCNN}(20, 35)$. | 140 |  |
| 2 · cơ bản | Tìm $\text{BCNN}(6, 27)$. | 54 |  |
| 3 · nâng cao | Tìm $\text{BCNN}(36, 42, 54)$. | 756 |  |
| 3 · nâng cao | Tìm $\text{ƯCLN}(6, 9, 24)$. | 3 |  |

### Phép tính với số nguyên

Mã `m6.integer_ops` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Tính giá trị của biểu thức (có dấu ngoặc)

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

Mã `m10.counting` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Nhân, chia với số có hai chữ số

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
