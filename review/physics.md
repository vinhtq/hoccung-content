# Học cùng · Vật lí: kỹ năng và câu hỏi mẫu để thầy cô xem lại

Tạo tự động ngày 20/12/2026 từ mã nguồn (hoccung-backend, `review_export`). 38 kỹ năng, lớp 6–12, 2 câu mẫu cho mỗi độ khó. Đừng sửa file này trực tiếp: góp ý vào file CSV đi kèm.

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

Ghi nhận xét vào file **physics.csv** (cột «Nhận xét: Đạt / Sửa / Bỏ» và «Góp ý»), mở bằng Excel hoặc Google Sheets.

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
- **Chấm đáp số có đơn vị (Vật lí):** chấp nhận mọi đơn vị cùng loại và tự đổi (45 km/h đúng với 12,5 m/s).
  Thiếu đơn vị: «giá trị đúng nhưng thiếu đơn vị», được nửa điểm. Sai loại đơn vị (N thay cho m/s): báo
  «đơn vị chưa đúng». Lệch đúng một hệ số đổi đơn vị (3,6; 10; 60; 100; 1000; 3600…): nhắc «kiểm tra bước đổi
  đơn vị». Sai số cho phép 0,2 %; câu yêu cầu làm tròn thì cho phép lệch nửa đơn vị của chữ số cuối.
- **Quy ước:** g = 10 m/s² (trừ khi đề cho số khác), dấu phẩy thập phân, lũy thừa của 10 viết 2,5.10^3.

## Lớp 6

### Đo chiều dài, đổi đơn vị độ dài

Mã `p6.length_units` · Học kì 1 · Vững sau ít nhất 8 câu · Nền Toán: Nhân, chia số thập phân

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Đổi 34 m sang cm. | 3400 cm | 1 m = 100 cm |
| 1 · làm quen | Đổi 13 m sang mm. | 13000 mm | 1 m = 1000 mm |
| 2 · cơ bản | Đổi 6,4 km sang m. | 6400 m | 1 km = 1000 m |
| 2 · cơ bản | Đổi 3 dm sang cm. | 30 cm | 1 dm = 10 cm |
| 3 · nâng cao | Đổi 1398 mm sang cm. | 139,8 cm | 1 cm = 10 mm |
| 3 · nâng cao | Đổi 6546 mm sang cm. | 654,6 cm | 1 cm = 10 mm |

### Đổi đơn vị khối lượng và thời gian

Mã `p6.mass_time_units` · Học kì 1 · Vững sau ít nhất 8 câu · Nền Toán: Nhân, chia số thập phân

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Đổi 12 giờ sang phút. | 720 phút | 1 giờ = 60 phút |
| 1 · làm quen | Đổi 13 phút sang giây. | 780 giây | 1 phút = 60 giây |
| 2 · cơ bản | Đổi 1,5 giờ sang phút. | 90 phút | 1 giờ = 60 phút |
| 2 · cơ bản | Đổi 1,5 tấn sang kg. | 1500 kg | 1 tấn = 1000 kg |
| 3 · nâng cao | Đổi 1500 phút sang giờ. | 25 giờ | 1 giờ = 60 phút |
| 3 · nâng cao | Đổi 1500 giây sang phút. | 25 phút | 1 phút = 60 giây |

### Thang nhiệt độ Celsius và Fahrenheit

Mã `p6.temperature_scales` · Học kì 1 · Vững sau ít nhất 8 câu · Nền Toán: Nhân, chia số thập phân

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Nhiệt độ 100 °C ứng với bao nhiêu độ Fahrenheit? | 212 °F | t(°F) = t(°C) × 1,8 + 32 |
| 1 · làm quen | Nhiệt độ 30 °C ứng với bao nhiêu độ Fahrenheit? | 86 °F | t(°F) = t(°C) × 1,8 + 32 |
| 2 · cơ bản | Nhiệt độ 34 °C ứng với bao nhiêu độ Fahrenheit? | 93,2 °F | t(°F) = t(°C) × 1,8 + 32 |
| 2 · cơ bản | Nhiệt độ 4 °C ứng với bao nhiêu độ Fahrenheit? | 39,2 °F | t(°F) = t(°C) × 1,8 + 32 |
| 3 · nâng cao | Nhiệt độ 212 °F ứng với bao nhiêu độ Celsius? | 100 °C | t(°C) = (t(°F) − 32) : 1,8 |
| 3 · nâng cao | Nhiệt độ 104 °F ứng với bao nhiêu độ Celsius? | 40 °C | t(°C) = (t(°F) − 32) : 1,8 |

### Khối lượng và trọng lượng (P = 10m)

Mã `p6.weight_mass` · Học kì 2 · Vững sau ít nhất 8 câu · Cần trước: Đổi đơn vị khối lượng và thời gian

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một vật có khối lượng 80 kg. Tính trọng lượng của vật. | 800 N | P = 10.m |
| 1 · làm quen | Một vật có khối lượng 36 kg. Tính trọng lượng của vật. | 360 N | P = 10.m |
| 2 · cơ bản | Một hộp sữa có khối lượng 750 g. Tính trọng lượng của hộp sữa. | 7,5 N | P = 10.m |
| 2 · cơ bản | Một hộp sữa có khối lượng 250 g. Tính trọng lượng của hộp sữa. | 2,5 N | P = 10.m |
| 3 · nâng cao | Một vật có trọng lượng 600 N. Tính khối lượng của vật. | 60 kg | m = P : 10 |
| 3 · nâng cao | Một vật có trọng lượng 2500 N. Tính khối lượng của vật. | 250 kg | m = P : 10 |

## Lớp 7

### Tốc độ chuyển động (v = s/t)

Mã `p7.speed` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Đo chiều dài, đổi đơn vị độ dài, Đổi đơn vị khối lượng và thời gian

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một ô tô đi được 240 km trong 6 giờ. Tính tốc độ của ô tô. | 40 km/h | v = s : t |
| 1 · làm quen | Một ô tô đi được 100 km trong 2 giờ. Tính tốc độ của ô tô. | 50 km/h | v = s : t |
| 2 · cơ bản | Một học sinh chạy 400 m trong 40 giây. Tính tốc độ của học sinh. | 10 m/s | v = s : t |
| 2 · cơ bản | Một học sinh chạy 125 m trong 25 giây. Tính tốc độ của học sinh. | 5 m/s | v = s : t |
| 3 · nâng cao | Một người đi xe đạp được 18 km trong 45 phút. Tính tốc độ của người đó theo km/h. | 24 km/h | v = s : t (đổi phút ra giờ) |
| 3 · nâng cao | Một người đi xe đạp được 18 km trong 30 phút. Tính tốc độ của người đó theo km/h. | 36 km/h | v = s : t (đổi phút ra giờ) |

### Đổi đơn vị tốc độ (km/h và m/s)

Mã `p7.speed_units` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Tốc độ chuyển động (v = s/t)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Đổi 18 km/h sang m/s. | 5 m/s | 1 km/h = 1000 m : 3600 s |
| 1 · làm quen | Đổi 90 km/h sang m/s. | 25 m/s | 1 km/h = 1000 m : 3600 s |
| 2 · cơ bản | Đổi 81 km/h sang m/s. | 22,5 m/s | 1 km/h = 1000 m : 3600 s |
| 2 · cơ bản | Đổi 45 km/h sang m/s. | 12,5 m/s | 1 km/h = 1000 m : 3600 s |
| 3 · nâng cao | Đổi 25 m/s sang km/h. | 90 km/h | 1 m/s = 3,6 km/h |
| 3 · nâng cao | Đổi 10 m/s sang km/h. | 36 km/h | 1 m/s = 3,6 km/h |

### Tính quãng đường, thời gian khi biết tốc độ

Mã `p7.distance_time` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Tốc độ chuyển động (v = s/t)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một ô tô đi với tốc độ 50 km/h trong 4 giờ. Tính quãng đường ô tô đi được. | 200 km | s = v.t |
| 1 · làm quen | Một ô tô đi với tốc độ 40 km/h trong 4 giờ. Tính quãng đường ô tô đi được. | 160 km | s = v.t |
| 2 · cơ bản | Một xe máy đi với tốc độ 54 km/h trong 40 phút. Tính quãng đường xe đi được. | 36 km | s = v.t |
| 2 · cơ bản | Một xe máy đi với tốc độ 36 km/h trong 20 phút. Tính quãng đường xe đi được. | 12 km | s = v.t |
| 3 · nâng cao | Một người chạy với tốc độ 4 m/s trên quãng đường 180 m. Tính thời gian người đó chạy hết quãng đường. | 45 s | t = s : v |
| 3 · nâng cao | Một người chạy với tốc độ 4 m/s trên quãng đường 480 m. Tính thời gian người đó chạy hết quãng đường. | 120 s | t = s : v |

### Âm phản xạ, tính khoảng cách bằng tiếng vang

Mã `p7.sound_echo` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Tính quãng đường, thời gian khi biết tốc độ

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Âm truyền trong không khí với tốc độ 340 m/s. Sau 0,2 s kể từ khi phát ra, âm đi được bao xa? | 68 m | s = v.t |
| 1 · làm quen | Âm truyền trong không khí với tốc độ 340 m/s. Sau 0,6 s kể từ khi phát ra, âm đi được bao xa? | 204 m | s = v.t |
| 2 · cơ bản | Âm truyền trong không khí với tốc độ 340 m/s. Một người nghe thấy tiếng vang từ vách núi sau 0,2 s kể từ khi phát âm. Tính khoảng cách từ người (máy) đến vách núi. | 34 m | d = v.t : 2 (âm đi rồi quay lại) |
| 2 · cơ bản | Âm truyền trong không khí với tốc độ 340 m/s. Một người nghe thấy tiếng vang từ vách núi sau 1 s kể từ khi phát âm. Tính khoảng cách từ người (máy) đến vách núi. | 170 m | d = v.t : 2 (âm đi rồi quay lại) |
| 3 · nâng cao | Âm truyền trong nước biển với tốc độ 1500 m/s. Một người nghe thấy tiếng vang từ đáy biển sau 1 s kể từ khi phát âm. Tính khoảng cách từ người (máy) đến đáy biển. | 750 m | d = v.t : 2 (âm đi rồi quay lại) |
| 3 · nâng cao | Âm truyền trong nước biển với tốc độ 1500 m/s. Một người nghe thấy tiếng vang từ đáy biển sau 1 s kể từ khi phát âm. Tính khoảng cách từ người (máy) đến đáy biển. | 750 m | d = v.t : 2 (âm đi rồi quay lại) |

## Lớp 8

### Khối lượng riêng (D = m/V)

Mã `p8.density` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Đổi đơn vị khối lượng và thời gian

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một khối nhôm có khối lượng 10,8 kg và thể tích 0,004 m³. Tính khối lượng riêng của nhôm. | 2700 kg/m³ | D = m : V |
| 1 · làm quen | Một khối đồng có khối lượng 89 kg và thể tích 0,01 m³. Tính khối lượng riêng của đồng. | 8900 kg/m³ | D = m : V |
| 2 · cơ bản | Một vật bằng đồng có thể tích 50 cm³. Biết khối lượng riêng của đồng là 8900 kg/m³. Tính khối lượng của vật. | 0,445 kg | m = D.V (đổi cm³ ra m³) |
| 2 · cơ bản | Một vật bằng sắt có thể tích 250 cm³. Biết khối lượng riêng của sắt là 7800 kg/m³. Tính khối lượng của vật. | 1,95 kg | m = D.V (đổi cm³ ra m³) |
| 3 · nâng cao | Một vật có khối lượng 54 g và khối lượng riêng 1000 kg/m³. Tính thể tích của vật theo cm³. | 54 cm³ | V = m : D |
| 3 · nâng cao | Một vật có khối lượng 89 g và khối lượng riêng 7800 kg/m³. Tính thể tích của vật theo cm³. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 11,41 cm³ | V = m : D |

### Áp suất trên bề mặt (p = F/S)

Mã `p8.pressure` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Khối lượng và trọng lượng (P = 10m)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một vật đặt trên mặt bàn, tác dụng lực ép 80 N lên diện tích 0,08 m². Tính áp suất lên mặt bàn. | 1000 Pa | p = F : S |
| 1 · làm quen | Một vật đặt trên mặt bàn, tác dụng lực ép 200 N lên diện tích 0,04 m². Tính áp suất lên mặt bàn. | 5000 Pa | p = F : S |
| 2 · cơ bản | Một người có khối lượng 45 kg đứng trên sàn, tổng diện tích hai bàn chân là 150 cm². Tính áp suất người đó tác dụng lên sàn. | 30000 Pa | p = F : S, F = P = 10.m (đổi cm² ra m²) |
| 2 · cơ bản | Một người có khối lượng 40 kg đứng trên sàn, tổng diện tích hai bàn chân là 400 cm². Tính áp suất người đó tác dụng lên sàn. | 10000 Pa | p = F : S, F = P = 10.m (đổi cm² ra m²) |
| 3 · nâng cao | Áp suất do một thùng hàng tác dụng lên sàn là 20000 Pa, diện tích mặt tiếp xúc là 0,05 m². Tính khối lượng của thùng hàng. | 100 kg | F = p.S, m = F : 10 |
| 3 · nâng cao | Áp suất do một thùng hàng tác dụng lên sàn là 25000 Pa, diện tích mặt tiếp xúc là 0,1 m². Tính khối lượng của thùng hàng. | 250 kg | F = p.S, m = F : 10 |

### Áp suất chất lỏng (p = d·h)

Mã `p8.liquid_pressure` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Áp suất trên bề mặt (p = F/S), Khối lượng riêng (D = m/V)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính áp suất của nước lên một điểm ở độ sâu 2 m. Biết trọng lượng riêng của nước là 10000 N/m³. | 20000 Pa | p = d.h |
| 1 · làm quen | Tính áp suất của nước lên một điểm ở độ sâu 5 m. Biết trọng lượng riêng của nước là 10000 N/m³. | 50000 Pa | p = d.h |
| 2 · cơ bản | Một bình cao 60 cm chứa đầy nước. Tính áp suất của nước lên một điểm cách đáy bình 25 cm. Trọng lượng riêng của nước là 10000 N/m³. | 3500 Pa | p = d.h, h tính từ mặt thoáng (đổi cm ra m) |
| 2 · cơ bản | Một bình cao 40 cm chứa đầy nước. Tính áp suất của nước lên một điểm cách đáy bình 30 cm. Trọng lượng riêng của nước là 10000 N/m³. | 1000 Pa | p = d.h, h tính từ mặt thoáng (đổi cm ra m) |
| 3 · nâng cao | Một thợ lặn chịu áp suất của nước biển là 120000 Pa. Trọng lượng riêng của nước biển là 10300 N/m³. Thợ lặn ở độ sâu bao nhiêu mét? (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 11,65 m | h = p : d |
| 3 · nâng cao | Một thợ lặn chịu áp suất của nước biển là 120000 Pa. Trọng lượng riêng của nước biển là 10300 N/m³. Thợ lặn ở độ sâu bao nhiêu mét? (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 11,65 m | h = p : d |

### Lực đẩy Archimedes (F = d·V)

Mã `p8.buoyancy` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Áp suất chất lỏng (p = d·h)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một vật có thể tích 0,01 m³ nhúng chìm hoàn toàn trong nước (trọng lượng riêng 10000 N/m³). Tính lực đẩy Archimedes tác dụng lên vật. | 100 N | F = d.V |
| 1 · làm quen | Một vật có thể tích 0,002 m³ nhúng chìm hoàn toàn trong nước (trọng lượng riêng 10000 N/m³). Tính lực đẩy Archimedes tác dụng lên vật. | 20 N | F = d.V |
| 2 · cơ bản | Một quả cầu có thể tích 500 cm³ nhúng chìm hoàn toàn trong nước (trọng lượng riêng 10000 N/m³). Tính lực đẩy Archimedes tác dụng lên quả cầu. | 5 N | F = d.V (đổi cm³ ra m³) |
| 2 · cơ bản | Một quả cầu có thể tích 200 cm³ nhúng chìm hoàn toàn trong nước (trọng lượng riêng 10000 N/m³). Tính lực đẩy Archimedes tác dụng lên quả cầu. | 2 N | F = d.V (đổi cm³ ra m³) |
| 3 · nâng cao | Treo một vật vào lực kế ngoài không khí, lực kế chỉ 15 N. Nhúng chìm vật trong nước, lực kế chỉ 11 N. Tính thể tích của vật theo cm³ (trọng lượng riêng của nước 10000 N/m³). | 400 cm³ | F = P1 − P2, V = F : d |
| 3 · nâng cao | Treo một vật vào lực kế ngoài không khí, lực kế chỉ 5 N. Nhúng chìm vật trong nước, lực kế chỉ 1 N. Tính thể tích của vật theo cm³ (trọng lượng riêng của nước 10000 N/m³). | 400 cm³ | F = P1 − P2, V = F : d |

### Đòn bẩy, moment lực

Mã `p8.lever` · Học kì 2 · Vững sau ít nhất 8 câu · Cần trước: Khối lượng và trọng lượng (P = 10m)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một đòn bẩy cân bằng (xem hình). Lực F1 = 30 N cách điểm tựa 3 m. Lực F2 cách điểm tựa 6 m. Tính F2. | 15 N | F1.d1 = F2.d2 |
| 1 · làm quen | Một đòn bẩy cân bằng (xem hình). Lực F1 = 20 N cách điểm tựa 2 m. Lực F2 cách điểm tựa 1 m. Tính F2. | 40 N | F1.d1 = F2.d2 |
| 2 · cơ bản | Một lực 50 N tác dụng vuông góc vào cờ lê, cách trục quay 80 cm. Tính moment lực. | 40 N.m | M = F.d (đổi cm ra m) |
| 2 · cơ bản | Một lực 50 N tác dụng vuông góc vào cờ lê, cách trục quay 80 cm. Tính moment lực. | 40 N.m | M = F.d (đổi cm ra m) |
| 3 · nâng cao | Dùng xà beng để bẩy một vật có khối lượng 30 kg. Vật cách điểm tựa 0,2 m, tay đặt cách điểm tựa 1,5 m. Tính lực tối thiểu tay cần tác dụng. | 40 N | P.d1 = F.d2, P = 10.m |
| 3 · nâng cao | Dùng xà beng để bẩy một vật có khối lượng 40 kg. Vật cách điểm tựa 0,3 m, tay đặt cách điểm tựa 2 m. Tính lực tối thiểu tay cần tác dụng. | 60 N | P.d1 = F.d2, P = 10.m |

## Lớp 9

### Công và công suất cơ học

Mã `p9.work_power` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Áp suất trên bề mặt (p = F/S), Tốc độ chuyển động (v = s/t)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một người kéo xe bằng lực 250 N, xe đi được 10 m theo hướng của lực. Tính công của lực kéo. | 2500 J | A = F.s |
| 1 · làm quen | Một người kéo xe bằng lực 100 N, xe đi được 10 m theo hướng của lực. Tính công của lực kéo. | 1000 J | A = F.s |
| 2 · cơ bản | Một máy nâng vật có khối lượng 50 kg lên cao 3 m trong 10 s. Tính công suất của máy (lấy P = 10.m). | 150 W | A = P.h, P(công suất) = A : t |
| 2 · cơ bản | Một máy nâng vật có khối lượng 80 kg lên cao 3 m trong 20 s. Tính công suất của máy (lấy P = 10.m). | 120 W | A = P.h, P(công suất) = A : t |
| 3 · nâng cao | Một động cơ có công suất 2 kW hoạt động trong 5 phút. Tính công động cơ thực hiện được. | 600000 J | A = P.t |
| 3 · nâng cao | Một động cơ có công suất 1 kW hoạt động trong 5 phút. Tính công động cơ thực hiện được. | 300000 J | A = P.t |

### Động năng, thế năng, cơ năng

Mã `p9.mechanical_energy` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Công và công suất cơ học

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một vật khối lượng 1 kg chuyển động với tốc độ 2 m/s. Tính động năng của vật. | 2 J | Wđ = ½.m.v² |
| 1 · làm quen | Một vật khối lượng 1 kg chuyển động với tốc độ 2 m/s. Tính động năng của vật. | 2 J | Wđ = ½.m.v² |
| 2 · cơ bản | Một quả bóng khối lượng 400 g ở độ cao 3 m so với mặt đất. Tính thế năng trọng trường của quả bóng (chọn gốc thế năng ở mặt đất, g = 10 m/s²). | 12 J | Wt = m.g.h |
| 2 · cơ bản | Một quả bóng khối lượng 250 g ở độ cao 3 m so với mặt đất. Tính thế năng trọng trường của quả bóng (chọn gốc thế năng ở mặt đất, g = 10 m/s²). | 7,5 J | Wt = m.g.h |
| 3 · nâng cao | Một ô tô khối lượng 1200 kg đang chạy với tốc độ 54 km/h. Tính động năng của ô tô. | 135000 J | Wđ = ½.m.v² (đổi km/h ra m/s) |
| 3 · nâng cao | Một ô tô khối lượng 1000 kg đang chạy với tốc độ 72 km/h. Tính động năng của ô tô. | 200000 J | Wđ = ½.m.v² (đổi km/h ra m/s) |

### Định luật Ohm (I = U/R)

Mã `p9.ohm_law` · Học kì 1 · Vững sau ít nhất 8 câu · Nền Toán: Tỉ lệ thức

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Đặt hiệu điện thế 5 V vào hai đầu điện trở 10 Ω. Tính cường độ dòng điện qua điện trở. | 0,5 A | I = U : R |
| 1 · làm quen | Đặt hiệu điện thế 4 V vào hai đầu điện trở 4 Ω. Tính cường độ dòng điện qua điện trở. | 1 A | I = U : R |
| 2 · cơ bản | Dòng điện 300 mA chạy qua một điện trở khi đặt vào hai đầu nó hiệu điện thế 3 V. Tính điện trở. | 10 Ω | R = U : I (đổi mA ra A) |
| 2 · cơ bản | Dòng điện 200 mA chạy qua một điện trở khi đặt vào hai đầu nó hiệu điện thế 3 V. Tính điện trở. | 15 Ω | R = U : I (đổi mA ra A) |
| 3 · nâng cao | Một điện trở 40 Ω có dòng điện 0,2 A chạy qua. Tính hiệu điện thế giữa hai đầu điện trở. | 8 V | U = I.R |
| 3 · nâng cao | Một điện trở 40 Ω có dòng điện 0,2 A chạy qua. Tính hiệu điện thế giữa hai đầu điện trở. | 8 V | U = I.R |

### Đoạn mạch nối tiếp, song song: điện trở tương đương

Mã `p9.resistors` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Định luật Ohm (I = U/R)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Hai điện trở R1 = 12 Ω và R2 = 15 Ω mắc nối tiếp. Tính điện trở tương đương. | 27 Ω | Rtđ = R1 + R2 |
| 1 · làm quen | Hai điện trở R1 = 6 Ω và R2 = 20 Ω mắc nối tiếp. Tính điện trở tương đương. | 26 Ω | Rtđ = R1 + R2 |
| 2 · cơ bản | Hai điện trở R1 = 4 Ω và R2 = 12 Ω mắc song song. Tính điện trở tương đương. | 3 Ω | 1/Rtđ = 1/R1 + 1/R2 |
| 2 · cơ bản | Hai điện trở R1 = 20 Ω và R2 = 30 Ω mắc song song. Tính điện trở tương đương. | 12 Ω | 1/Rtđ = 1/R1 + 1/R2 |
| 3 · nâng cao | Hai điện trở R1 = 20 Ω và R2 = 30 Ω mắc song song vào hiệu điện thế 12 V. Tính cường độ dòng điện trong mạch chính. | 1 A | Rtđ = R1.R2 : (R1 + R2), I = U : Rtđ |
| 3 · nâng cao | Hai điện trở R1 = 10 Ω và R2 = 15 Ω mắc song song vào hiệu điện thế 6 V. Tính cường độ dòng điện trong mạch chính. | 1 A | Rtđ = R1.R2 : (R1 + R2), I = U : Rtđ |

### Công suất điện, năng lượng điện (kWh, tiền điện)

Mã `p9.electric_energy` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Định luật Ohm (I = U/R)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một bóng đèn hoạt động ở hiệu điện thế 12 V, dòng điện qua đèn là 2 A. Tính công suất của đèn. | 24 W | P = U.I |
| 1 · làm quen | Một bóng đèn hoạt động ở hiệu điện thế 220 V, dòng điện qua đèn là 2,5 A. Tính công suất của đèn. | 550 W | P = U.I |
| 2 · cơ bản | Một ấm điện có công suất 2000 W, mỗi ngày dùng 5 giờ. Tính điện năng ấm tiêu thụ trong 30 ngày theo kWh. | 300 kWh | A = P.t |
| 2 · cơ bản | Một ấm điện có công suất 100 W, mỗi ngày dùng 2 giờ. Tính điện năng ấm tiêu thụ trong 30 ngày theo kWh. | 6 kWh | A = P.t |
| 3 · nâng cao | Một bàn là 1500 W hoạt động trong 30 phút. Tính điện năng tiêu thụ theo jun. | 2,7.10^6 J | A = P.t (đổi phút ra giây) |
| 3 · nâng cao | Một bàn là 1000 W hoạt động trong 15 phút. Tính điện năng tiêu thụ theo jun. | 900000 J | A = P.t (đổi phút ra giây) |

### Thấu kính hội tụ: vị trí và độ cao của ảnh

Mã `p9.thin_lens` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Đo chiều dài, đổi đơn vị độ dài · Nền Toán: Phương trình bậc nhất một ẩn, Cộng, trừ phân số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một vật đặt trước thấu kính hội tụ có tiêu cự 15 cm, cách thấu kính 30 cm. Ảnh thật cách thấu kính bao nhiêu? | 30 cm | 1/f = 1/d + 1/d' |
| 1 · làm quen | Một vật đặt trước thấu kính hội tụ có tiêu cự 15 cm, cách thấu kính 30 cm. Ảnh thật cách thấu kính bao nhiêu? | 30 cm | 1/f = 1/d + 1/d' |
| 2 · cơ bản | Một vật cao 2 cm đặt vuông góc với trục chính của thấu kính hội tụ tiêu cự 20 cm, cách thấu kính 80 cm. Tính chiều cao của ảnh. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 0,67 cm | 1/f = 1/d + 1/d', h'/h = d'/d |
| 2 · cơ bản | Một vật cao 3 cm đặt vuông góc với trục chính của thấu kính hội tụ tiêu cự 10 cm, cách thấu kính 20 cm. Tính chiều cao của ảnh. | 3 cm | 1/f = 1/d + 1/d', h'/h = d'/d |
| 3 · nâng cao | Một vật cao 1 cm đặt vuông góc với trục chính của thấu kính hội tụ tiêu cự 12 cm, cách thấu kính 15 cm. Tính chiều cao của ảnh. | 4 cm | 1/f = 1/d + 1/d', h'/h = d'/d |
| 3 · nâng cao | Một vật cao 1 cm đặt vuông góc với trục chính của thấu kính hội tụ tiêu cự 20 cm, cách thấu kính 50 cm. Tính chiều cao của ảnh. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 0,67 cm | 1/f = 1/d + 1/d', h'/h = d'/d |

## Lớp 10

### Chuyển động thẳng biến đổi đều

Mã `p10.uniform_acceleration` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Đổi đơn vị tốc độ (km/h và m/s)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một xe bắt đầu tăng tốc từ 5 m/s với gia tốc 1 m/s². Tính vận tốc của xe sau 5 s. | 10 m/s | v = v0 + a.t |
| 1 · làm quen | Một xe bắt đầu tăng tốc từ 0 m/s với gia tốc 1 m/s². Tính vận tốc của xe sau 10 s. | 10 m/s | v = v0 + a.t |
| 2 · cơ bản | Một ô tô tăng tốc đều từ 18 km/h lên 54 km/h trong 10 s. Tính gia tốc của ô tô. | 1 m/s² | a = (v − v0) : t (đổi km/h ra m/s) |
| 2 · cơ bản | Một ô tô tăng tốc đều từ 0 km/h lên 36 km/h trong 10 s. Tính gia tốc của ô tô. | 1 m/s² | a = (v − v0) : t (đổi km/h ra m/s) |
| 3 · nâng cao | Một ô tô đang chạy với vận tốc 15 m/s thì hãm phanh, chuyển động chậm dần đều với gia tốc có độ lớn 1 m/s². Tính quãng đường ô tô đi được cho đến khi dừng lại. | 112,5 m | v² − v0² = 2.a.s |
| 3 · nâng cao | Một ô tô đang chạy với vận tốc 20 m/s thì hãm phanh, chuyển động chậm dần đều với gia tốc có độ lớn 1 m/s². Tính quãng đường ô tô đi được cho đến khi dừng lại. | 200 m | v² − v0² = 2.a.s |

### Rơi tự do

Mã `p10.free_fall` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Chuyển động thẳng biến đổi đều

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một vật rơi tự do từ trạng thái nghỉ. Lấy g = 10 m/s². Tính quãng đường vật rơi trong 2 s đầu. | 20 m | s = ½.g.t² |
| 1 · làm quen | Một vật rơi tự do từ trạng thái nghỉ. Lấy g = 10 m/s². Tính quãng đường vật rơi trong 1 s đầu. | 5 m | s = ½.g.t² |
| 2 · cơ bản | Thả một vật rơi tự do từ độ cao 125 m. Lấy g = 10 m/s². Tính thời gian rơi của vật. | 5 s | h = ½.g.t² |
| 2 · cơ bản | Thả một vật rơi tự do từ độ cao 80 m. Lấy g = 10 m/s². Tính thời gian rơi của vật. | 4 s | h = ½.g.t² |
| 3 · nâng cao | Thả một vật rơi tự do từ độ cao 45 m. Lấy g = 10 m/s². Tính vận tốc của vật ngay khi chạm đất. | 30 m/s | v² = 2.g.h |
| 3 · nâng cao | Thả một vật rơi tự do từ độ cao 50 m. Lấy g = 10 m/s². Tính vận tốc của vật ngay khi chạm đất. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 31,62 m/s | v² = 2.g.h |

### Định luật 2 Newton (F = m·a)

Mã `p10.newton_second_law` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Chuyển động thẳng biến đổi đều

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một vật khối lượng 50 kg chuyển động với gia tốc 4 m/s². Tính hợp lực tác dụng lên vật. | 200 N | F = m.a |
| 1 · làm quen | Một vật khối lượng 2 kg chuyển động với gia tốc 1 m/s². Tính hợp lực tác dụng lên vật. | 2 N | F = m.a |
| 2 · cơ bản | Một lực 2 N tác dụng vào vật khối lượng 500 g. Tính gia tốc của vật. | 4 m/s² | a = F : m (đổi g ra kg) |
| 2 · cơ bản | Một lực 3 N tác dụng vào vật khối lượng 200 g. Tính gia tốc của vật. | 15 m/s² | a = F : m (đổi g ra kg) |
| 3 · nâng cao | Một ô tô khối lượng 1000 kg tăng tốc đều từ nghỉ lên 15 m/s trong 5 s. Tính hợp lực tác dụng lên ô tô. | 3000 N | a = v : t, F = m.a |
| 3 · nâng cao | Một ô tô khối lượng 1000 kg tăng tốc đều từ nghỉ lên 20 m/s trong 10 s. Tính hợp lực tác dụng lên ô tô. | 2000 N | a = v : t, F = m.a |

### Lực ma sát trượt

Mã `p10.friction` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Định luật 2 Newton (F = m·a)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một vật khối lượng 5 kg trượt trên mặt sàn nằm ngang, hệ số ma sát trượt 0,1. Lấy g = 10 m/s². Tính độ lớn lực ma sát trượt. | 5 N | Fms = μ.N = μ.m.g |
| 1 · làm quen | Một vật khối lượng 10 kg trượt trên mặt sàn nằm ngang, hệ số ma sát trượt 0,2. Lấy g = 10 m/s². Tính độ lớn lực ma sát trượt. | 20 N | Fms = μ.N = μ.m.g |
| 2 · cơ bản | Kéo một vật khối lượng 2 kg trên sàn nằm ngang bằng lực 150 N theo phương ngang. Hệ số ma sát trượt 0,1, g = 10 m/s². Tính gia tốc của vật. | 74 m/s² | F − Fms = m.a |
| 2 · cơ bản | Kéo một vật khối lượng 2 kg trên sàn nằm ngang bằng lực 100 N theo phương ngang. Hệ số ma sát trượt 0,3, g = 10 m/s². Tính gia tốc của vật. | 47 m/s² | F − Fms = m.a |
| 3 · nâng cao | Một vật trượt trên sàn nằm ngang với vận tốc ban đầu 8 m/s rồi dừng lại do ma sát. Hệ số ma sát trượt 0,1, g = 10 m/s². Tính quãng đường vật trượt được. | 32 m | a = −μ.g, v² − v0² = 2.a.s |
| 3 · nâng cao | Một vật trượt trên sàn nằm ngang với vận tốc ban đầu 10 m/s rồi dừng lại do ma sát. Hệ số ma sát trượt 0,1, g = 10 m/s². Tính quãng đường vật trượt được. | 50 m | a = −μ.g, v² − v0² = 2.a.s |

### Động lượng, định luật bảo toàn động lượng

Mã `p10.momentum` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Định luật 2 Newton (F = m·a)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính động lượng của một vật khối lượng 60 kg chuyển động với vận tốc 2 m/s. | 120 kg.m/s | p = m.v |
| 1 · làm quen | Tính động lượng của một vật khối lượng 5 kg chuyển động với vận tốc 10 m/s. | 50 kg.m/s | p = m.v |
| 2 · cơ bản | Một quả bóng khối lượng 100 g bay với tốc độ 72 km/h. Tính độ lớn động lượng của quả bóng. | 2 kg.m/s | p = m.v (đổi đơn vị) |
| 2 · cơ bản | Một quả bóng khối lượng 400 g bay với tốc độ 72 km/h. Tính độ lớn động lượng của quả bóng. | 8 kg.m/s | p = m.v (đổi đơn vị) |
| 3 · nâng cao | Vật 1 khối lượng 3 kg chuyển động với vận tốc 4 m/s tới va chạm mềm với vật 2 khối lượng 1 kg đang đứng yên. Sau va chạm hai vật dính vào nhau. Tính vận tốc của hai vật ngay sau va chạm. | 3 m/s | m1.v1 = (m1 + m2).v |
| 3 · nâng cao | Vật 1 khối lượng 3 kg chuyển động với vận tốc 2 m/s tới va chạm mềm với vật 2 khối lượng 4 kg đang đứng yên. Sau va chạm hai vật dính vào nhau. Tính vận tốc của hai vật ngay sau va chạm. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 0,86 m/s | m1.v1 = (m1 + m2).v |

### Định luật bảo toàn cơ năng

Mã `p10.energy_conservation` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Động năng, thế năng, cơ năng, Rơi tự do

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một vật trượt không ma sát từ đỉnh một mặt dốc cao 45 m, vận tốc ban đầu bằng 0. Lấy g = 10 m/s². Tính vận tốc của vật ở chân dốc. | 30 m/s | m.g.h = ½.m.v² |
| 1 · làm quen | Một vật trượt không ma sát từ đỉnh một mặt dốc cao 3 m, vận tốc ban đầu bằng 0. Lấy g = 10 m/s². Tính vận tốc của vật ở chân dốc. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 7,75 m/s | m.g.h = ½.m.v² |
| 2 · cơ bản | Một vật trượt không ma sát từ đỉnh một mặt dốc cao 3 m, vận tốc ban đầu bằng 0. Lấy g = 10 m/s². Tính vận tốc của vật ở chân dốc. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 7,75 m/s | m.g.h = ½.m.v² |
| 2 · cơ bản | Một vật trượt không ma sát từ đỉnh một mặt dốc cao 5 m, vận tốc ban đầu bằng 0. Lấy g = 10 m/s². Tính vận tốc của vật ở chân dốc. | 10 m/s | m.g.h = ½.m.v² |
| 3 · nâng cao | Ném một vật thẳng đứng lên trên với vận tốc 10 m/s, bỏ qua sức cản không khí, g = 10 m/s². Tính độ cao cực đại vật đạt được so với điểm ném. | 5 m | ½.m.v0² = m.g.h |
| 3 · nâng cao | Ném một vật thẳng đứng lên trên với vận tốc 30 m/s, bỏ qua sức cản không khí, g = 10 m/s². Tính độ cao cực đại vật đạt được so với điểm ném. | 45 m | ½.m.v0² = m.g.h |

### Chuyển động tròn đều, gia tốc hướng tâm

Mã `p10.circular_motion` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Chuyển động thẳng biến đổi đều

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một vật chuyển động tròn đều với tốc độ 10 m/s trên đường tròn bán kính 4 m. Tính gia tốc hướng tâm. | 25 m/s² | aht = v² : r |
| 1 · làm quen | Một vật chuyển động tròn đều với tốc độ 5 m/s trên đường tròn bán kính 1 m. Tính gia tốc hướng tâm. | 25 m/s² | aht = v² : r |
| 2 · cơ bản | Một điểm trên vành bánh xe bán kính 0,2 m quay đều với chu kì 5 s. Tính tốc độ của điểm đó. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 0,25 m/s | v = 2πr : T |
| 2 · cơ bản | Một điểm trên vành bánh xe bán kính 0,2 m quay đều với chu kì 4 s. Tính tốc độ của điểm đó. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 0,31 m/s | v = 2πr : T |
| 3 · nâng cao | Một quạt quay đều 60 vòng/phút. Tính tốc độ góc của quạt theo rad/s. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 6,28 rad/s | ω = 2π.n (n tính theo vòng/giây) |
| 3 · nâng cao | Một quạt quay đều 300 vòng/phút. Tính tốc độ góc của quạt theo rad/s. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 31,42 rad/s | ω = 2π.n (n tính theo vòng/giây) |

## Lớp 11

### Dao động điều hòa: chu kì, tần số, tần số góc

Mã `p11.harmonic_oscillation` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Chuyển động tròn đều, gia tốc hướng tâm

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một vật dao động điều hòa với chu kì 0,5 s. Tính tần số dao động. | 2 Hz | f = 1 : T |
| 1 · làm quen | Một vật dao động điều hòa với chu kì 0,2 s. Tính tần số dao động. | 5 Hz | f = 1 : T |
| 2 · cơ bản | Một vật thực hiện 50 dao động toàn phần trong 5 s. Tính chu kì dao động. | 0,1 s | T = t : n |
| 2 · cơ bản | Một vật thực hiện 10 dao động toàn phần trong 10 s. Tính chu kì dao động. | 1 s | T = t : n |
| 3 · nâng cao | Một vật dao động điều hòa với biên độ 2 cm và tần số 1 Hz. Tính tốc độ cực đại của vật theo cm/s. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 12,57 cm/s | vmax = ω.A = 2πf.A |
| 3 · nâng cao | Một vật dao động điều hòa với biên độ 4 cm và tần số 2 Hz. Tính tốc độ cực đại của vật theo cm/s. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 50,27 cm/s | vmax = ω.A = 2πf.A |

### Con lắc lò xo, con lắc đơn

Mã `p11.spring_pendulum` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Dao động điều hòa: chu kì, tần số, tần số góc

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một con lắc lò xo gồm vật nặng 1 kg gắn vào lò xo có độ cứng 40 N/m. Tính chu kì dao động. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 0,99 s | T = 2π.√(m/k) |
| 1 · làm quen | Một con lắc lò xo gồm vật nặng 2 kg gắn vào lò xo có độ cứng 50 N/m. Tính chu kì dao động. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 1,26 s | T = 2π.√(m/k) |
| 2 · cơ bản | Một con lắc lò xo gồm vật nặng 500 g gắn vào lò xo có độ cứng 160 N/m. Tính chu kì dao động. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 0,35 s | T = 2π.√(m/k) |
| 2 · cơ bản | Một con lắc lò xo gồm vật nặng 250 g gắn vào lò xo có độ cứng 40 N/m. Tính chu kì dao động. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 0,5 s | T = 2π.√(m/k) |
| 3 · nâng cao | Một con lắc đơn có chiều dài dây 25 cm dao động nhỏ tại nơi có g = 9,8 m/s². Tính chu kì dao động. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 1 s | T = 2π.√(l/g) |
| 3 · nâng cao | Một con lắc đơn có chiều dài dây 25 cm dao động nhỏ tại nơi có g = 9,8 m/s². Tính chu kì dao động. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 1 s | T = 2π.√(l/g) |

### Sóng: bước sóng, tốc độ truyền sóng (v = λf)

Mã `p11.waves` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Dao động điều hòa: chu kì, tần số, tần số góc

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một sóng có bước sóng 0,2 m, tần số 10 Hz. Tính tốc độ truyền sóng. | 2 m/s | v = λ.f |
| 1 · làm quen | Một sóng có bước sóng 1 m, tần số 50 Hz. Tính tốc độ truyền sóng. | 50 m/s | v = λ.f |
| 2 · cơ bản | Âm có tần số 500 Hz truyền với tốc độ 1500 m/s. Tính bước sóng theo cm. | 300 cm | λ = v : f |
| 2 · cơ bản | Âm có tần số 170 Hz truyền với tốc độ 340 m/s. Tính bước sóng theo cm. | 200 cm | λ = v : f |
| 3 · nâng cao | Một người quan sát thấy một cánh hoa nhô lên 7 lần trong 10 s, khoảng cách giữa hai đỉnh sóng liên tiếp là 2 m. Tính tốc độ truyền sóng trên mặt nước. | 1,2 m/s | T = t : n, v = λ : T |
| 3 · nâng cao | Một người quan sát thấy một cánh hoa nhô lên 6 lần trong 10 s, khoảng cách giữa hai đỉnh sóng liên tiếp là 3 m. Tính tốc độ truyền sóng trên mặt nước. | 1,5 m/s | T = t : n, v = λ : T |

### Định luật Coulomb

Mã `p11.coulomb` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Định luật 2 Newton (F = m·a)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Hai điện tích điểm q1 = 5 µC và q2 = 4 µC đặt cách nhau 10 cm trong chân không. Tính độ lớn lực tương tác giữa chúng (k = 9.10^9 N.m²/C²). | 18 N | F = k.|q1.q2| : r² |
| 1 · làm quen | Hai điện tích điểm q1 = 3 µC và q2 = 1 µC đặt cách nhau 30 cm trong chân không. Tính độ lớn lực tương tác giữa chúng (k = 9.10^9 N.m²/C²). | 0,3 N | F = k.|q1.q2| : r² |
| 2 · cơ bản | Hai điện tích điểm q1 = 5 nC và q2 = 4 nC đặt cách nhau 3 cm trong chân không. Tính độ lớn lực tương tác giữa chúng (k = 9.10^9 N.m²/C²). | 2.10^-4 N | F = k.|q1.q2| : r² |
| 2 · cơ bản | Hai điện tích điểm q1 = 5 nC và q2 = 2 nC đặt cách nhau 20 cm trong chân không. Tính độ lớn lực tương tác giữa chúng (k = 9.10^9 N.m²/C²). | 2,25.10^-6 N | F = k.|q1.q2| : r² |
| 3 · nâng cao | Hai điện tích điểm đặt cách nhau 3 cm. Muốn lực tương tác giữa chúng tăng 9 lần thì phải đặt chúng cách nhau bao nhiêu? | 1 cm | F tỉ lệ nghịch với r² |
| 3 · nâng cao | Hai điện tích điểm đặt cách nhau 3 cm. Muốn lực tương tác giữa chúng tăng 4 lần thì phải đặt chúng cách nhau bao nhiêu? | 1,5 cm | F tỉ lệ nghịch với r² |

### Điện trường của điện tích điểm

Mã `p11.electric_field` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Định luật Coulomb

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính độ lớn cường độ điện trường do điện tích điểm Q = 2 nC gây ra tại điểm cách nó 30 cm trong chân không (k = 9.10^9 N.m²/C²). | 200 V/m | E = k.|Q| : r² |
| 1 · làm quen | Tính độ lớn cường độ điện trường do điện tích điểm Q = 2 nC gây ra tại điểm cách nó 30 cm trong chân không (k = 9.10^9 N.m²/C²). | 200 V/m | E = k.|Q| : r² |
| 2 · cơ bản | Tính độ lớn cường độ điện trường do điện tích điểm Q = 5 µC gây ra tại điểm cách nó 30 cm trong chân không (k = 9.10^9 N.m²/C²). | 500000 V/m | E = k.|Q| : r² |
| 2 · cơ bản | Tính độ lớn cường độ điện trường do điện tích điểm Q = 4 µC gây ra tại điểm cách nó 30 cm trong chân không (k = 9.10^9 N.m²/C²). | 400000 V/m | E = k.|Q| : r² |
| 3 · nâng cao | Một điện tích q = 5 nC đặt trong điện trường đều có cường độ 2000 V/m. Tính độ lớn lực điện tác dụng lên q. | 1.10^-5 N | F = |q|.E |
| 3 · nâng cao | Một điện tích q = 10 nC đặt trong điện trường đều có cường độ 5000 V/m. Tính độ lớn lực điện tác dụng lên q. | 5.10^-5 N | F = |q|.E |

### Tụ điện: điện tích, năng lượng

Mã `p11.capacitor` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Điện trường của điện tích điểm

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một tụ điện có điện dung 2 µF được nối vào hiệu điện thế 50 V. Tính điện tích của tụ. | 1.10^-4 C | Q = C.U |
| 1 · làm quen | Một tụ điện có điện dung 5 µF được nối vào hiệu điện thế 50 V. Tính điện tích của tụ. | 2,5.10^-4 C | Q = C.U |
| 2 · cơ bản | Một tụ điện có điện dung 20 µF được nối vào hiệu điện thế 6 V. Tính năng lượng điện trường trong tụ. | 3,6.10^-4 J | W = ½.C.U² |
| 2 · cơ bản | Một tụ điện có điện dung 5 µF được nối vào hiệu điện thế 6 V. Tính năng lượng điện trường trong tụ. | 9.10^-5 J | W = ½.C.U² |
| 3 · nâng cao | Một tụ điện tích được 200 µC khi nối vào hiệu điện thế 100 V. Tính điện dung của tụ. | 2.10^-6 F | C = Q : U |
| 3 · nâng cao | Một tụ điện tích được 120 µC khi nối vào hiệu điện thế 12 V. Tính điện dung của tụ. | 1.10^-5 F | C = Q : U |

### Định luật Ohm cho toàn mạch (nguồn có điện trở trong)

Mã `p11.emf_circuit` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Đoạn mạch nối tiếp, song song: điện trở tương đương

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một nguồn điện có suất điện động 24 V, điện trở trong 1 Ω, mắc với điện trở ngoài 11 Ω. Tính cường độ dòng điện trong mạch. | 2 A | I = E : (R + r) |
| 1 · làm quen | Một nguồn điện có suất điện động 12 V, điện trở trong 1 Ω, mắc với điện trở ngoài 10 Ω. Tính cường độ dòng điện trong mạch. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 1,09 A | I = E : (R + r) |
| 2 · cơ bản | Một nguồn điện có suất điện động 6 V, điện trở trong 1 Ω, mắc với điện trở ngoài 5 Ω. Tính hiệu điện thế giữa hai cực của nguồn. | 5 V | I = E : (R + r), U = I.R |
| 2 · cơ bản | Một nguồn điện có suất điện động 9 V, điện trở trong 2 Ω, mắc với điện trở ngoài 5 Ω. Tính hiệu điện thế giữa hai cực của nguồn. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 6,43 V | I = E : (R + r), U = I.R |
| 3 · nâng cao | Một nguồn điện có suất điện động 6 V, điện trở trong 1 Ω, mắc với điện trở ngoài 2 Ω. Tính công suất tiêu thụ ở mạch ngoài. | 8 W | I = E : (R + r), P = I².R |
| 3 · nâng cao | Một nguồn điện có suất điện động 9 V, điện trở trong 1 Ω, mắc với điện trở ngoài 5 Ω. Tính công suất tiêu thụ ở mạch ngoài. | 11,25 W | I = E : (R + r), P = I².R |

## Lớp 12

### Nhiệt lượng, nhiệt dung riêng (Q = mcΔt)

Mã `p12.heat` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Thang nhiệt độ Celsius và Fahrenheit

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính nhiệt lượng cần cung cấp để đun nóng 1 kg nước tăng thêm 10 °C. Nhiệt dung riêng của nước 4200 J/kg.K. | 42000 J | Q = m.c.Δt |
| 1 · làm quen | Tính nhiệt lượng cần cung cấp để đun nóng 3 kg nước tăng thêm 20 °C. Nhiệt dung riêng của nước 4200 J/kg.K. | 252000 J | Q = m.c.Δt |
| 2 · cơ bản | Đun 1,5 lít nước từ 20 °C đến khi sôi (100 °C). Tính nhiệt lượng nước thu vào theo kJ. Khối lượng riêng của nước 1 kg/lít, nhiệt dung riêng 4200 J/kg.K. | 504 kJ | Q = m.c.Δt |
| 2 · cơ bản | Đun 1,5 lít nước từ 25 °C đến khi sôi (100 °C). Tính nhiệt lượng nước thu vào theo kJ. Khối lượng riêng của nước 1 kg/lít, nhiệt dung riêng 4200 J/kg.K. | 472,5 kJ | Q = m.c.Δt |
| 3 · nâng cao | Đổ 2 kg nước ở 100 °C vào 1 kg nước ở 30 °C. Bỏ qua trao đổi nhiệt với bình và môi trường. Tính nhiệt độ khi cân bằng nhiệt. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 76,67 °C | m1.c.(t1 − t) = m2.c.(t − t2) |
| 3 · nâng cao | Đổ 2 kg nước ở 80 °C vào 2 kg nước ở 30 °C. Bỏ qua trao đổi nhiệt với bình và môi trường. Tính nhiệt độ khi cân bằng nhiệt. | 55 °C | m1.c.(t1 − t) = m2.c.(t − t2) |

### Phương trình trạng thái khí lí tưởng

Mã `p12.ideal_gas` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Nhiệt lượng, nhiệt dung riêng (Q = mcΔt)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một lượng khí ở nhiệt độ không đổi có áp suất 1 atm, thể tích 6 lít. Nén khí đến thể tích 3 lít. Tính áp suất của khí. | 2 atm | p1.V1 = p2.V2 |
| 1 · làm quen | Một lượng khí ở nhiệt độ không đổi có áp suất 1 atm, thể tích 4 lít. Nén khí đến thể tích 2 lít. Tính áp suất của khí. | 2 atm | p1.V1 = p2.V2 |
| 2 · cơ bản | Một lượng khí có thể tích 6 lít ở 27 °C. Đun nóng đẳng áp đến 127 °C. Tính thể tích khí lúc sau. | 8 L | V1/T1 = V2/T2 (T = t + 273) |
| 2 · cơ bản | Một lượng khí có thể tích 6 lít ở 27 °C. Đun nóng đẳng áp đến 127 °C. Tính thể tích khí lúc sau. | 8 L | V1/T1 = V2/T2 (T = t + 273) |
| 3 · nâng cao | Một lượng khí có áp suất 1 atm, thể tích 10 lít, nhiệt độ 300 K. Biến đổi đến áp suất 2 atm và nhiệt độ 450 K. Tính thể tích lúc sau. | 7,5 L | p1.V1/T1 = p2.V2/T2 |
| 3 · nâng cao | Một lượng khí có áp suất 2 atm, thể tích 10 lít, nhiệt độ 300 K. Biến đổi đến áp suất 3 atm và nhiệt độ 400 K. Tính thể tích lúc sau. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 8,89 L | p1.V1/T1 = p2.V2/T2 |

### Lực từ tác dụng lên đoạn dây dẫn

Mã `p12.magnetic_force` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Định luật Ohm (I = U/R)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một đoạn dây dẫn dài 2 m có dòng điện 5 A đặt vuông góc với đường sức của từ trường đều B = 0,5 T. Tính độ lớn lực từ tác dụng lên đoạn dây. | 5 N | F = B.I.l |
| 1 · làm quen | Một đoạn dây dẫn dài 0,5 m có dòng điện 2 A đặt vuông góc với đường sức của từ trường đều B = 0,5 T. Tính độ lớn lực từ tác dụng lên đoạn dây. | 0,5 N | F = B.I.l |
| 2 · cơ bản | Một đoạn dây dẫn dài 10 cm có dòng điện 5 A đặt trong từ trường đều B = 0,05 T, hợp với đường sức góc 90°. Tính độ lớn lực từ tác dụng lên đoạn dây. | 0,025 N | F = B.I.l.sin α |
| 2 · cơ bản | Một đoạn dây dẫn dài 10 cm có dòng điện 4 A đặt trong từ trường đều B = 0,01 T, hợp với đường sức góc 90°. Tính độ lớn lực từ tác dụng lên đoạn dây. | 0,004 N | F = B.I.l.sin α |
| 3 · nâng cao | Một đoạn dây dẫn dài 50 cm có dòng điện 10 A đặt trong từ trường đều B = 0,01 T, hợp với đường sức góc 30°. Tính độ lớn lực từ tác dụng lên đoạn dây. | 0,025 N | F = B.I.l.sin α |
| 3 · nâng cao | Một đoạn dây dẫn dài 20 cm có dòng điện 4 A đặt trong từ trường đều B = 0,01 T, hợp với đường sức góc 30°. Tính độ lớn lực từ tác dụng lên đoạn dây. | 0,004 N | F = B.I.l.sin α |

### Từ thông, suất điện động cảm ứng

Mã `p12.induction` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Lực từ tác dụng lên đoạn dây dẫn

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một khung dây phẳng diện tích 20 cm² đặt trong từ trường đều B = 0,2 T, mặt khung vuông góc với đường sức từ. Tính từ thông qua khung. | 4.10^-4 Wb | Φ = B.S.cos α |
| 1 · làm quen | Một khung dây phẳng diện tích 200 cm² đặt trong từ trường đều B = 0,1 T, mặt khung vuông góc với đường sức từ. Tính từ thông qua khung. | 0,002 Wb | Φ = B.S.cos α |
| 2 · cơ bản | Một khung dây gồm 50 vòng, diện tích mỗi vòng 200 cm², đặt vuông góc với đường sức của từ trường đều B = 0,1 T. Trong 0,02 s, từ trường giảm đều về 0. Tính độ lớn suất điện động cảm ứng. | 5 V | e = N.|ΔΦ| : Δt |
| 2 · cơ bản | Một khung dây gồm 100 vòng, diện tích mỗi vòng 100 cm², đặt vuông góc với đường sức của từ trường đều B = 0,1 T. Trong 0,05 s, từ trường giảm đều về 0. Tính độ lớn suất điện động cảm ứng. | 2 V | e = N.|ΔΦ| : Δt |
| 3 · nâng cao | Một khung dây gồm 50 vòng, diện tích mỗi vòng 50 cm², điện trở 1 Ω, đặt vuông góc với đường sức của từ trường đều B = 0,2 T. Trong 0,02 s, từ trường giảm đều về 0. Tính cường độ dòng điện cảm ứng. | 2,5 A | e = N.|ΔΦ| : Δt, I = e : R |
| 3 · nâng cao | Một khung dây gồm 1 vòng, diện tích mỗi vòng 100 cm², điện trở 2 Ω, đặt vuông góc với đường sức của từ trường đều B = 0,1 T. Trong 0,01 s, từ trường giảm đều về 0. Tính cường độ dòng điện cảm ứng. | 0,05 A | e = N.|ΔΦ| : Δt, I = e : R |

### Định luật phóng xạ, chu kì bán rã

Mã `p12.radioactive_decay` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Đổi đơn vị khối lượng và thời gian · Nền Toán: Lũy thừa và lôgarit

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một mẫu chất phóng xạ có chu kì bán rã 5 ngày, ban đầu có 320 g. Sau 10 ngày còn lại bao nhiêu gam? | 80 g | m = m0 : 2^(t/T) |
| 1 · làm quen | Một mẫu chất phóng xạ có chu kì bán rã 5 ngày, ban đầu có 320 g. Sau 15 ngày còn lại bao nhiêu gam? | 40 g | m = m0 : 2^(t/T) |
| 2 · cơ bản | Một mẫu chất phóng xạ ban đầu có 400 g, chu kì bán rã 2 giờ. Sau 2 giờ, khối lượng đã bị phân rã là bao nhiêu? | 200 g | Δm = m0.(1 − 2^(−t/T)) |
| 2 · cơ bản | Một mẫu chất phóng xạ ban đầu có 100 g, chu kì bán rã 10 giờ. Sau 30 giờ, khối lượng đã bị phân rã là bao nhiêu? | 87,5 g | Δm = m0.(1 − 2^(−t/T)) |
| 3 · nâng cao | Sau 2 ngày, khối lượng một chất phóng xạ giảm còn 1/2 so với ban đầu. Tính chu kì bán rã của chất đó. | 2 ngày | m = m0 : 2^(t/T) |
| 3 · nâng cao | Sau 2 ngày, khối lượng một chất phóng xạ giảm còn 1/2 so với ban đầu. Tính chu kì bán rã của chất đó. | 2 ngày | m = m0 : 2^(t/T) |
