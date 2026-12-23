# Học cùng · Tiếng Anh: kỹ năng và câu hỏi mẫu để thầy cô xem lại

Tạo tự động ngày 23/12/2026 từ mã nguồn (hoccung-backend, `review_export`). 27 kỹ năng, lớp 1–5, 2 câu mẫu cho mỗi độ khó. Đừng sửa file này trực tiếp: góp ý vào file CSV đi kèm.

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

Ghi nhận xét vào file **english.csv** (cột «Nhận xét: Đạt / Sửa / Bỏ» và «Góp ý»), mở bằng Excel hoặc Google Sheets.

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
- **Nguồn câu hỏi (Tiếng Anh):** khi học sinh làm bài, không có câu nào do AI viết ra. Câu hỏi được ghép từ
  `hoccung-content/english/vocab.yaml` (từ vựng theo chủ đề, kèm nghĩa tiếng Việt) và
  `hoccung-content/english/grammar.yaml` (câu điền chỗ trống, kèm nghĩa). Đây là **bản nháp đầu, soạn với
  sự hỗ trợ của AI**, chưa được giáo viên duyệt: xin thầy cô xem cả hai file, không chỉ câu mẫu dưới đây.
- **Dạng câu:** từ vựng: độ khó 1 hỏi nghĩa của từ tiếng Anh (3 phương án), độ khó 2 hỏi từ tiếng Anh của một
  nghĩa tiếng Việt (4 phương án), độ khó 3 tự gõ từ tiếng Anh. Ngữ pháp: điền chỗ trống, độ khó 1 có 2 phương
  án, độ khó 2 có đủ phương án, độ khó 3 tự gõ (câu đáp dài như chào hỏi, từ để hỏi thì vẫn chọn).
- **Chấm câu tự gõ:** không phân biệt chữ hoa, chữ thường, dấu câu; chấp nhận các cách viết trong danh sách
  (grey/gray, rubber/eraser).
- **Phát âm, nói, viết đoạn:** luyện trong phần trò chuyện với AI, không tính vào mức nắm vững.

## Lớp 1

### Chào hỏi (Hello, Goodbye, How are you?)

Mã `e1.greetings` · Học kì 1 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Chọn câu đáp phù hợp.  A: Hello! — B: …… A. Goodbye!  B. Hello! | Hello! | A: Hello! — B: Hello! (Xin chào! — Xin chào!) |
| 1 · làm quen | Chọn câu đáp phù hợp.  A: Nice to meet you. — B: …… A. I'm fine, thanks.  B. Nice to meet you, too. | Nice to meet you, too. | A: Nice to meet you. — B: Nice to meet you, too. (Rất vui được gặp bạn. — Mình cũng rất vui được gặp bạn.) |
| 2 · cơ bản | Chọn câu đáp phù hợp.  A: How are you? — B: …… A. My name is Nam.  B. Goodbye!  C. I'm fine, thank you.  D. I'm eight. | I'm fine, thank you. | A: How are you? — B: I'm fine, thank you. (Bạn khoẻ không? — Mình khoẻ, cảm ơn bạn.) |
| 2 · cơ bản | Chọn câu đáp phù hợp.  A: Hello! — B: …… A. I'm seven.  B. Goodbye!  C. Hello!  D. Thank you. | Hello! | A: Hello! — B: Hello! (Xin chào! — Xin chào!) |
| 3 · nâng cao | Chọn câu đáp phù hợp.  A: Good morning, teacher! — B: …… A. Good morning, class!  B. You're welcome.  C. I'm six.  D. Good night! | Good morning, class! | A: Good morning, teacher! — B: Good morning, class! (Chào buổi sáng cô ạ! — Chào buổi sáng các em!) |
| 3 · nâng cao | Chọn câu đáp phù hợp.  A: Goodbye! — B: …… A. Bye! See you later.  B. I'm fine.  C. Thank you.  D. Hello! | Bye! See you later. | A: Goodbye! — B: Bye! See you later. (Tạm biệt! — Tạm biệt! Hẹn gặp lại.) |

### Màu sắc

Mã `e1.colours` · Học kì 1 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ «yellow» nghĩa là gì? A. màu vàng  B. màu hồng  C. màu xanh dương | màu vàng | yellow = màu vàng. |
| 1 · làm quen | Từ «purple» nghĩa là gì? A. màu tím  B. màu đen  C. màu đỏ | màu tím | purple = màu tím. |
| 2 · cơ bản | «màu trắng» trong tiếng Anh là gì? A. purple  B. white  C. grey  D. red | white | white = màu trắng. |
| 2 · cơ bản | «màu cam» trong tiếng Anh là gì? A. white  B. orange  C. blue  D. red | orange | orange = màu cam. |
| 3 · nâng cao | Viết bằng tiếng Anh: «màu xanh dương» | blue | blue = màu xanh dương. |
| 3 · nâng cao | Viết bằng tiếng Anh: «màu nâu» | brown | brown = màu nâu. |

### Số đếm 1–10

Mã `e1.numbers` · Học kì 1 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ «ten» nghĩa là gì? A. số 5  B. số 10  C. số 7 | số 10 | ten = số 10. |
| 1 · làm quen | Từ «nine» nghĩa là gì? A. số 8  B. số 10  C. số 9 | số 9 | nine = số 9. |
| 2 · cơ bản | «số 7» trong tiếng Anh là gì? A. four  B. eight  C. seven  D. five | seven | seven = số 7. |
| 2 · cơ bản | «số 1» trong tiếng Anh là gì? A. five  B. one  C. ten  D. seven | one | one = số 1. |
| 3 · nâng cao | Viết bằng tiếng Anh: «số 6» | six | six = số 6. |
| 3 · nâng cao | Viết bằng tiếng Anh: «số 4» | four | four = số 4. |

### Con vật

Mã `e1.animals` · Học kì 2 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ «duck» nghĩa là gì? A. con lợn  B. con vịt  C. con ngựa | con vịt | duck = con vịt. |
| 1 · làm quen | Từ «chicken» nghĩa là gì? A. con ngựa  B. con gà  C. con lợn | con gà | chicken = con gà. |
| 2 · cơ bản | «con chim» trong tiếng Anh là gì? A. dog  B. pig  C. bird  D. monkey | bird | bird = con chim. |
| 2 · cơ bản | «con gà» trong tiếng Anh là gì? A. monkey  B. rabbit  C. chicken  D. bird | chicken | chicken = con gà. |
| 3 · nâng cao | Viết bằng tiếng Anh: «con gà» | chicken | chicken = con gà. |
| 3 · nâng cao | Viết bằng tiếng Anh: «con chim» | bird | bird = con chim. |

### Đồ dùng học tập

Mã `e1.school_things` · Học kì 2 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ «board» nghĩa là gì? A. cái bảng  B. cái cặp  C. cái thước kẻ | cái bảng | board = cái bảng. |
| 1 · làm quen | Từ «book» nghĩa là gì? A. quyển sách  B. hộp bút  C. cái cặp | quyển sách | book = quyển sách. |
| 2 · cơ bản | «quyển vở» trong tiếng Anh là gì? A. ruler  B. chair  C. notebook  D. bag | notebook | notebook = quyển vở. |
| 2 · cơ bản | «cục tẩy» trong tiếng Anh là gì? A. pencil  B. rubber  C. board  D. notebook | rubber | rubber = cục tẩy. |
| 3 · nâng cao | Viết bằng tiếng Anh: «cái thước kẻ» | ruler | ruler = cái thước kẻ. |
| 3 · nâng cao | Viết bằng tiếng Anh: «cái thước kẻ» | ruler | ruler = cái thước kẻ. |

## Lớp 2

### Gia đình

Mã `e2.family` · Học kì 1 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ «grandmother» nghĩa là gì? A. chú / bác / cậu  B. bà  C. gia đình | bà | grandmother = bà. |
| 1 · làm quen | Từ «mother» nghĩa là gì? A. mẹ  B. ông  C. gia đình | mẹ | mother = mẹ. |
| 2 · cơ bản | «ông» trong tiếng Anh là gì? A. father  B. aunt  C. uncle  D. grandfather | grandfather | grandfather = ông. |
| 2 · cơ bản | «chị gái / em gái» trong tiếng Anh là gì? A. sister  B. mother  C. grandmother  D. baby | sister | sister = chị gái / em gái. |
| 3 · nâng cao | Viết bằng tiếng Anh: «mẹ» | mother | mother = mẹ. |
| 3 · nâng cao | Viết bằng tiếng Anh: «bố» | father | father = bố. |

### Bộ phận cơ thể

Mã `e2.body` · Học kì 1 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ «head» nghĩa là gì? A. cái răng  B. khuôn mặt  C. cái đầu | cái đầu | head = cái đầu. |
| 1 · làm quen | Từ «mouth» nghĩa là gì? A. cái miệng  B. khuôn mặt  C. cái tai | cái miệng | mouth = cái miệng. |
| 2 · cơ bản | «cánh tay» trong tiếng Anh là gì? A. arm  B. hand  C. eye  D. head | arm | arm = cánh tay. |
| 2 · cơ bản | «bàn tay» trong tiếng Anh là gì? A. mouth  B. hand  C. hair  D. foot | hand | hand = bàn tay. |
| 3 · nâng cao | Viết bằng tiếng Anh: «cái chân (cẳng chân)» | leg | leg = cái chân (cẳng chân). |
| 3 · nâng cao | Viết bằng tiếng Anh: «bàn tay» | hand | hand = bàn tay. |

### This is… / That is… / What is this?

Mã `e2.this_that` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Đồ dùng học tập

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Chọn từ đúng điền vào chỗ trống.  …… is my mother. (mẹ đứng cạnh mình) A. That  B. This | This | This is my mother. (mẹ đứng cạnh mình) (Đây là mẹ của mình.) |
| 1 · làm quen | Chọn từ đúng điền vào chỗ trống.  Is that a cat? — No, it ……. It's a dog. A. aren't  B. isn't | isn't | Is that a cat? — No, it isn't. It's a dog. (Kia có phải con mèo không? — Không phải. Đó là con chó.) |
| 2 · cơ bản | Chọn từ đúng điền vào chỗ trống.  What is this? — …… a ruler. A. It's  B. I'm  C. They're | It's | What is this? — It's a ruler. (Đây là cái gì? — Đó là cái thước.) |
| 2 · cơ bản | Chọn từ đúng điền vào chỗ trống.  Is this your bag? — Yes, it ……. A. are  B. is  C. am | is | Is this your bag? — Yes, it is. (Đây có phải cặp của bạn không? — Đúng vậy.) |
| 3 · nâng cao | Điền từ còn thiếu:  Is that a cat? — No, it ……. It's a dog. | isn't | Is that a cat? — No, it isn't. It's a dog. (Kia có phải con mèo không? — Không phải. Đó là con chó.) |
| 3 · nâng cao | Điền từ còn thiếu:  …… is a kite. (con diều ở trên trời, xa mình) | That | That is a kite. (con diều ở trên trời, xa mình) (Kia là một con diều.) |

### Đồ ăn, đồ uống

Mã `e2.food` · Học kì 2 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ «noodles» nghĩa là gì? A. mì  B. quả trứng  C. quả táo | mì | noodles = mì. |
| 1 · làm quen | Từ «rice» nghĩa là gì? A. thịt gà  B. cơm  C. bánh mì | cơm | rice = cơm. |
| 2 · cơ bản | «cơm» trong tiếng Anh là gì? A. chicken  B. rice  C. bread  D. candy | rice | rice = cơm. |
| 2 · cơ bản | «mì» trong tiếng Anh là gì? A. cake  B. orange juice  C. bread  D. noodles | noodles | noodles = mì. |
| 3 · nâng cao | Viết bằng tiếng Anh: «bánh mì» | bread | bread = bánh mì. |
| 3 · nâng cao | Viết bằng tiếng Anh: «thịt gà» | chicken | chicken = thịt gà. |

### Đồ chơi

Mã `e2.toys` · Học kì 2 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ «doll» nghĩa là gì? A. quả bóng  B. xe đạp  C. búp bê | búp bê | doll = búp bê. |
| 1 · làm quen | Từ «robot» nghĩa là gì? A. gấu bông  B. rô-bốt  C. trò ghép hình | rô-bốt | robot = rô-bốt. |
| 2 · cơ bản | «búp bê» trong tiếng Anh là gì? A. kite  B. bike  C. ball  D. doll | doll | doll = búp bê. |
| 2 · cơ bản | «rô-bốt» trong tiếng Anh là gì? A. puzzle  B. car  C. kite  D. robot | robot | robot = rô-bốt. |
| 3 · nâng cao | Viết bằng tiếng Anh: «ô tô» | car | car = ô tô. |
| 3 · nâng cao | Viết bằng tiếng Anh: «con diều» | kite | kite = con diều. |

## Lớp 3

### Số đếm 11–20

Mã `e3.numbers_20` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Số đếm 1–10

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ «eleven» nghĩa là gì? A. số 13  B. số 11  C. số 16 | số 11 | eleven = số 11. |
| 1 · làm quen | Từ «twenty» nghĩa là gì? A. số 20  B. số 15  C. số 11 | số 20 | twenty = số 20. |
| 2 · cơ bản | «số 18» trong tiếng Anh là gì? A. twelve  B. nineteen  C. eighteen  D. fifteen | eighteen | eighteen = số 18. |
| 2 · cơ bản | «số 13» trong tiếng Anh là gì? A. fourteen  B. thirteen  C. seventeen  D. eighteen | thirteen | thirteen = số 13. |
| 3 · nâng cao | Viết bằng tiếng Anh: «số 19» | nineteen | nineteen = số 19. |
| 3 · nâng cao | Viết bằng tiếng Anh: «số 14» | fourteen | fourteen = số 14. |

### Mạo từ a / an

Mã `e3.a_an` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: Đồ dùng học tập

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Chọn từ đúng điền vào chỗ trống.  This is …… umbrella. A. a  B. an | an | This is an umbrella. (Đây là một cái ô.) |
| 1 · làm quen | Chọn từ đúng điền vào chỗ trống.  This is …… umbrella. A. an  B. a | an | This is an umbrella. (Đây là một cái ô.) |
| 2 · cơ bản | Chọn từ đúng điền vào chỗ trống.  My mother is …… teacher. A. a  B. an | a | My mother is a teacher. (Mẹ mình là một giáo viên.) |
| 2 · cơ bản | Chọn từ đúng điền vào chỗ trống.  I have …… egg. A. a  B. an | an | I have an egg. (Mình có một quả trứng.) |
| 3 · nâng cao | Điền từ còn thiếu:  It's …… apple. | an | It's an apple. (Đó là một quả táo.) |
| 3 · nâng cao | Điền từ còn thiếu:  That is …… elephant. | an | That is an elephant. (Kia là một con voi.) |

### Động từ to be (am / is / are)

Mã `e3.be` · Học kì 1 · Vững sau ít nhất 5 câu · Cần trước: This is… / That is… / What is this?

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Chọn từ đúng điền vào chỗ trống.  The cat …… black. A. is  B. are | is | The cat is black. (Con mèo màu đen.) |
| 1 · làm quen | Chọn từ đúng điền vào chỗ trống.  Nam and Mai …… classmates. A. is  B. are | are | Nam and Mai are classmates. (Nam và Mai là bạn cùng lớp.) |
| 2 · cơ bản | Chọn từ đúng điền vào chỗ trống.  They …… my friends. A. is  B. am  C. are | are | They are my friends. (Họ là bạn của mình.) |
| 2 · cơ bản | Chọn từ đúng điền vào chỗ trống.  He …… ten years old. A. are  B. am  C. is | is | He is ten years old. (Bạn ấy mười tuổi.) |
| 3 · nâng cao | Điền từ còn thiếu:  She …… my sister. | is | She is my sister. (Bạn ấy là em gái mình.) |
| 3 · nâng cao | Điền từ còn thiếu:  Nam and Mai …… classmates. | are | Nam and Mai are classmates. (Nam và Mai là bạn cùng lớp.) |

### Ngôi nhà, các phòng

Mã `e3.house` · Học kì 1 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ «house» nghĩa là gì? A. ngôi nhà  B. phòng khách  C. khu vườn | ngôi nhà | house = ngôi nhà. |
| 1 · làm quen | Từ «garden» nghĩa là gì? A. khu vườn  B. phòng ngủ  C. cái giường | khu vườn | garden = khu vườn. |
| 2 · cơ bản | «cái đèn» trong tiếng Anh là gì? A. kitchen  B. door  C. lamp  D. bathroom | lamp | lamp = cái đèn. |
| 2 · cơ bản | «ghế sô-pha» trong tiếng Anh là gì? A. table  B. sofa  C. living room  D. bedroom | sofa | sofa = ghế sô-pha. |
| 3 · nâng cao | Viết bằng tiếng Anh: «khu vườn» | garden | garden = khu vườn. |
| 3 · nâng cao | Viết bằng tiếng Anh: «phòng ngủ» | bedroom | bedroom = phòng ngủ. |

### Danh từ số nhiều (cats, boxes, children)

Mã `e3.plural` · Học kì 2 · Vững sau ít nhất 5 câu · Cần trước: Mạo từ a / an

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Chọn từ đúng điền vào chỗ trống.  one child, four …… A. childs  B. children | children | one child, four children (một đứa trẻ, bốn đứa trẻ) |
| 1 · làm quen | Chọn từ đúng điền vào chỗ trống.  one foot, two …… A. foots  B. feet | feet | one foot, two feet (một bàn chân, hai bàn chân) |
| 2 · cơ bản | Chọn từ đúng điền vào chỗ trống.  one dog, six …… A. doges  B. dog  C. dogs | dogs | one dog, six dogs (một con chó, sáu con chó) |
| 2 · cơ bản | Chọn từ đúng điền vào chỗ trống.  one tooth, many …… A. tooths  B. teeths  C. teeth | teeth | one tooth, many teeth (một cái răng, nhiều cái răng) |
| 3 · nâng cao | Điền từ còn thiếu:  one mouse, two …… | mice | one mouse, two mice (một con chuột, hai con chuột) |
| 3 · nâng cao | Điền từ còn thiếu:  one watch, two …… | watches | one watch, two watches (một cái đồng hồ đeo tay, hai cái) |

### Quần áo

Mã `e3.clothes` · Học kì 2 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ «shoes» nghĩa là gì? A. quần dài  B. đôi giày  C. áo phông | đôi giày | shoes = đôi giày. |
| 1 · làm quen | Từ «jacket» nghĩa là gì? A. áo phông  B. áo khoác  C. áo sơ mi | áo khoác | jacket = áo khoác. |
| 2 · cơ bản | «váy liền» trong tiếng Anh là gì? A. dress  B. skirt  C. socks  D. trousers | dress | dress = váy liền. |
| 2 · cơ bản | «đôi giày» trong tiếng Anh là gì? A. shorts  B. shoes  C. jacket  D. shirt | shoes | shoes = đôi giày. |
| 3 · nâng cao | Viết bằng tiếng Anh: «cái mũ» | hat | hat = cái mũ. |
| 3 · nâng cao | Viết bằng tiếng Anh: «áo sơ mi» | shirt | shirt = áo sơ mi. |

## Lớp 4

### Các ngày trong tuần

Mã `e4.days` · Học kì 1 · Vững sau ít nhất 6 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ «Wednesday» nghĩa là gì? A. thứ Ba  B. thứ Tư  C. Chủ nhật | thứ Tư | Wednesday = thứ Tư. |
| 1 · làm quen | Từ «Sunday» nghĩa là gì? A. Chủ nhật  B. thứ Ba  C. thứ Năm | Chủ nhật | Sunday = Chủ nhật. |
| 2 · cơ bản | «chủ nhật» trong tiếng Anh là gì? A. Tuesday  B. Wednesday  C. Friday  D. Sunday | Sunday | Sunday = Chủ nhật. |
| 2 · cơ bản | «thứ sáu» trong tiếng Anh là gì? A. Friday  B. Saturday  C. Sunday  D. Tuesday | Friday | Friday = thứ Sáu. |
| 3 · nâng cao | Viết bằng tiếng Anh: «Chủ nhật» | Sunday | Sunday = Chủ nhật. |
| 3 · nâng cao | Viết bằng tiếng Anh: «Chủ nhật» | Sunday | Sunday = Chủ nhật. |

### Nghề nghiệp

Mã `e4.jobs` · Học kì 1 · Vững sau ít nhất 6 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ «pilot» nghĩa là gì? A. nông dân  B. phi công  C. ca sĩ | phi công | pilot = phi công. |
| 1 · làm quen | Từ «farmer» nghĩa là gì? A. nông dân  B. y tá  C. học sinh | nông dân | farmer = nông dân. |
| 2 · cơ bản | «nông dân» trong tiếng Anh là gì? A. farmer  B. police officer  C. singer  D. pilot | farmer | farmer = nông dân. |
| 2 · cơ bản | «đầu bếp» trong tiếng Anh là gì? A. driver  B. police officer  C. cook  D. worker | cook | cook = đầu bếp. |
| 3 · nâng cao | Viết bằng tiếng Anh: «đầu bếp» | cook | cook = đầu bếp. |
| 3 · nâng cao | Viết bằng tiếng Anh: «ca sĩ» | singer | singer = ca sĩ. |

### Giới từ chỉ vị trí (in, on, under, next to, behind)

Mã `e4.prepositions` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Động từ to be (am / is / are)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Chọn từ đúng điền vào chỗ trống.  The cat is …… the box. (ở bên trong hộp) A. in  B. on | in | The cat is in the box. (ở bên trong hộp) (Con mèo ở trong hộp.) |
| 1 · làm quen | Chọn từ đúng điền vào chỗ trống.  Mai sits …… Nam. (ngồi ngay cạnh Nam) A. under  B. next to | next to | Mai sits next to Nam. (ngồi ngay cạnh Nam) (Mai ngồi cạnh Nam.) |
| 2 · cơ bản | Chọn từ đúng điền vào chỗ trống.  The lamp is …… the bed. (ở ngay bên cạnh giường) A. under  B. on  C. in  D. next to | next to | The lamp is next to the bed. (ở ngay bên cạnh giường) (Cái đèn ở cạnh giường.) |
| 2 · cơ bản | Chọn từ đúng điền vào chỗ trống.  The cat is …… the box. (ở bên trong hộp) A. in  B. under  C. on  D. next to | in | The cat is in the box. (ở bên trong hộp) (Con mèo ở trong hộp.) |
| 3 · nâng cao | Điền từ còn thiếu:  The lamp is …… the bed. (ở ngay bên cạnh giường) | next to | The lamp is next to the bed. (ở ngay bên cạnh giường) (Cái đèn ở cạnh giường.) |
| 3 · nâng cao | Điền từ còn thiếu:  The ball is …… the chair. (ở bên dưới ghế) | under | The ball is under the chair. (ở bên dưới ghế) (Quả bóng ở dưới ghế.) |

### Can / can't (khả năng)

Mã `e4.can` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Động từ to be (am / is / are)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Chọn từ đúng điền vào chỗ trống.  A horse …… run fast. A. can  B. can't | can | A horse can run fast. (Con ngựa chạy nhanh được.) |
| 1 · làm quen | Chọn từ đúng điền vào chỗ trống.  A fish …… swim. A. can  B. can't | can | A fish can swim. (Con cá biết bơi.) |
| 2 · cơ bản | Chọn từ đúng điền vào chỗ trống.  A bird …… fly. A. can  B. can't | can | A bird can fly. (Con chim biết bay.) |
| 2 · cơ bản | Chọn từ đúng điền vào chỗ trống.  A baby …… drive a car. A. can  B. can't | can't | A baby can't drive a car. (Em bé không biết lái ô tô.) |
| 3 · nâng cao | Điền từ còn thiếu:  A bird …… fly. | can | A bird can fly. (Con chim biết bay.) |
| 3 · nâng cao | Điền từ còn thiếu:  …… you swim? — Yes, I can. | Can | Can you swim? — Yes, I can. (Bạn có biết bơi không? — Có, mình biết.) |

### Các tháng trong năm

Mã `e4.months` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Các ngày trong tuần

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ «January» nghĩa là gì? A. tháng Mười Hai  B. tháng Một  C. tháng Tám | tháng Một | January = tháng Một. |
| 1 · làm quen | Từ «April» nghĩa là gì? A. tháng Chín  B. tháng Mười Một  C. tháng Tư | tháng Tư | April = tháng Tư. |
| 2 · cơ bản | «tháng tư» trong tiếng Anh là gì? A. March  B. February  C. September  D. April | April | April = tháng Tư. |
| 2 · cơ bản | «tháng bảy» trong tiếng Anh là gì? A. December  B. September  C. April  D. July | July | July = tháng Bảy. |
| 3 · nâng cao | Viết bằng tiếng Anh: «tháng Sáu» | June | June = tháng Sáu. |
| 3 · nâng cao | Viết bằng tiếng Anh: «tháng Mười» | October | October = tháng Mười. |

### Thì hiện tại đơn (I like / she likes)

Mã `e4.present_simple` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Động từ to be (am / is / are)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Chọn từ đúng điền vào chỗ trống.  My mother …… TV in the evening. (watch) A. watch  B. watches | watches | My mother watches TV in the evening. (watch) (Mẹ mình xem ti vi vào buổi tối.) |
| 1 · làm quen | Chọn từ đúng điền vào chỗ trống.  I …… apples. (like) A. likes  B. like | like | I like apples. (like) (Mình thích táo.) |
| 2 · cơ bản | Chọn từ đúng điền vào chỗ trống.  He …… to school by bike. (go) A. gos  B. goes  C. go | goes | He goes to school by bike. (go) (Bạn ấy đi học bằng xe đạp.) |
| 2 · cơ bản | Chọn từ đúng điền vào chỗ trống.  We …… English on Monday. (have) A. have  B. haves  C. has | have | We have English on Monday. (have) (Chúng mình có tiết tiếng Anh vào thứ Hai.) |
| 3 · nâng cao | Điền từ còn thiếu:  I …… apples. (like) | like | I like apples. (like) (Mình thích táo.) |
| 3 · nâng cao | Điền từ còn thiếu:  We …… English on Monday. (have) | have | We have English on Monday. (have) (Chúng mình có tiết tiếng Anh vào thứ Hai.) |

## Lớp 5

### Thời tiết, các mùa

Mã `e5.weather` · Học kì 1 · Vững sau ít nhất 6 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ «cold» nghĩa là gì? A. trời nhiều mây  B. mùa xuân  C. trời lạnh | trời lạnh | cold = trời lạnh. |
| 1 · làm quen | Từ «spring» nghĩa là gì? A. trời nắng  B. mùa hè  C. mùa xuân | mùa xuân | spring = mùa xuân. |
| 2 · cơ bản | «trời nắng» trong tiếng Anh là gì? A. winter  B. spring  C. windy  D. sunny | sunny | sunny = trời nắng. |
| 2 · cơ bản | «trời có gió» trong tiếng Anh là gì? A. rainy  B. winter  C. windy  D. hot | windy | windy = trời có gió. |
| 3 · nâng cao | Viết bằng tiếng Anh: «mùa hè» | summer | summer = mùa hè. |
| 3 · nâng cao | Viết bằng tiếng Anh: «trời có gió» | windy | windy = trời có gió. |

### Từ để hỏi (What, Where, When, Who, How)

Mã `e5.wh_questions` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Thì hiện tại đơn (I like / she likes)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Chọn từ đúng điền vào chỗ trống.  …… is your birthday? — It's in May. A. When  B. Where | When | When is your birthday? — It's in May. (Sinh nhật bạn khi nào? — Vào tháng Năm.) |
| 1 · làm quen | Chọn từ đúng điền vào chỗ trống.  …… is that man? — He's my uncle. A. Who  B. What | Who | Who is that man? — He's my uncle. (Người đàn ông kia là ai? — Đó là chú của mình.) |
| 2 · cơ bản | Chọn từ đúng điền vào chỗ trống.  …… old are you? — I'm ten. A. Who  B. How  C. What  D. When | How | How old are you? — I'm ten. (Bạn bao nhiêu tuổi? — Mình mười tuổi.) |
| 2 · cơ bản | Chọn từ đúng điền vào chỗ trống.  …… are you? — I'm fine, thank you. A. How  B. Where  C. What  D. Who | How | How are you? — I'm fine, thank you. (Bạn có khoẻ không? — Mình khoẻ, cảm ơn.) |
| 3 · nâng cao | Chọn từ đúng điền vào chỗ trống.  …… do you get up? — At six o'clock. A. Where  B. When  C. What colour  D. Who | When | When do you get up? — At six o'clock. (Bạn ngủ dậy lúc nào? — Lúc sáu giờ.) |
| 3 · nâng cao | Chọn từ đúng điền vào chỗ trống.  …… old are you? — I'm ten. A. Who  B. How  C. When  D. What | How | How old are you? — I'm ten. (Bạn bao nhiêu tuổi? — Mình mười tuổi.) |

### Địa điểm trong thành phố

Mã `e5.places` · Học kì 1 · Vững sau ít nhất 6 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ «library» nghĩa là gì? A. sở thú  B. bệnh viện  C. thư viện | thư viện | library = thư viện. |
| 1 · làm quen | Từ «zoo» nghĩa là gì? A. thư viện  B. rạp chiếu phim  C. sở thú | sở thú | zoo = sở thú. |
| 2 · cơ bản | «siêu thị» trong tiếng Anh là gì? A. bookshop  B. school  C. supermarket  D. hospital | supermarket | supermarket = siêu thị. |
| 2 · cơ bản | «rạp chiếu phim» trong tiếng Anh là gì? A. cinema  B. bookshop  C. park  D. post office | cinema | cinema = rạp chiếu phim. |
| 3 · nâng cao | Viết bằng tiếng Anh: «siêu thị» | supermarket | supermarket = siêu thị. |
| 3 · nâng cao | Viết bằng tiếng Anh: «trường học» | school | school = trường học. |

### Quá khứ của to be (was / were)

Mã `e5.past_be` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Động từ to be (am / is / are)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Chọn từ đúng điền vào chỗ trống.  She …… ill last week. A. were  B. was | was | She was ill last week. (Tuần trước bạn ấy bị ốm.) |
| 1 · làm quen | Chọn từ đúng điền vào chỗ trống.  My parents …… at work this morning. A. were  B. was | were | My parents were at work this morning. (Sáng nay bố mẹ mình đi làm.) |
| 2 · cơ bản | Chọn từ đúng điền vào chỗ trống.  She …… ill last week. A. was  B. were  C. is | was | She was ill last week. (Tuần trước bạn ấy bị ốm.) |
| 2 · cơ bản | Chọn từ đúng điền vào chỗ trống.  Was he happy? — Yes, he ……. A. were  B. is  C. was | was | Was he happy? — Yes, he was. (Bạn ấy có vui không? — Có.) |
| 3 · nâng cao | Điền từ còn thiếu:  The books …… on the table last night. | were | The books were on the table last night. (Tối qua mấy quyển sách ở trên bàn.) |
| 3 · nâng cao | Điền từ còn thiếu:  We …… in Đà Nẵng last summer. | were | We were in Đà Nẵng last summer. (Mùa hè năm ngoái chúng mình ở Đà Nẵng.) |

### Thì quá khứ đơn (played, went, ate)

Mã `e5.past_simple` · Học kì 2 · Vững sau ít nhất 6 câu · Cần trước: Quá khứ của to be (was / were), Thì hiện tại đơn (I like / she likes)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Chọn từ đúng điền vào chỗ trống.  She …… a cake yesterday. (eat) A. eated  B. ate | ate | She ate a cake yesterday. (eat) (Hôm qua bạn ấy ăn một cái bánh.) |
| 1 · làm quen | Chọn từ đúng điền vào chỗ trống.  She …… a letter to her friend. (write) A. writed  B. wrote | wrote | She wrote a letter to her friend. (write) (Bạn ấy viết thư cho bạn của mình.) |
| 2 · cơ bản | Chọn từ đúng điền vào chỗ trống.  I …… my grandparents last week. (visit) A. visitted  B. visit  C. visited | visited | I visited my grandparents last week. (visit) (Tuần trước mình đến thăm ông bà.) |
| 2 · cơ bản | Chọn từ đúng điền vào chỗ trống.  She …… a letter to her friend. (write) A. writed  B. write  C. wrote | wrote | She wrote a letter to her friend. (write) (Bạn ấy viết thư cho bạn của mình.) |
| 3 · nâng cao | Điền từ còn thiếu:  I …… my grandparents last week. (visit) | visited | I visited my grandparents last week. (visit) (Tuần trước mình đến thăm ông bà.) |
| 3 · nâng cao | Điền từ còn thiếu:  They …… a lot of animals at the zoo. (see) | saw | They saw a lot of animals at the zoo. (see) (Họ nhìn thấy rất nhiều con vật ở sở thú.) |
