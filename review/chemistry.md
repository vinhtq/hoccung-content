# Học cùng · Hoá học: kỹ năng và câu hỏi mẫu để thầy cô xem lại

Tạo tự động ngày 20/12/2026 từ mã nguồn (hoccung-backend, `review_export`). 42 kỹ năng, lớp 7–12, 2 câu mẫu cho mỗi độ khó. Đừng sửa file này trực tiếp: góp ý vào file CSV đi kèm.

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

Ghi nhận xét vào file **chemistry.csv** (cột «Nhận xét: Đạt / Sửa / Bỏ» và «Góp ý»), mở bằng Excel hoặc Google Sheets.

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
- **Chấm đáp số có đơn vị (Hoá học):** như Vật lí: chấp nhận đơn vị cùng loại và tự đổi (250 mL đúng với
  0,25 L; 0,5 mol/L đúng với 0,5 M; «nguyên tử», «phân tử» được hiểu là số hạt). Thiếu đơn vị được nửa điểm;
  sai loại đơn vị (mol thay cho M) báo «đơn vị chưa đúng». pH, hoá trị, số oxi hoá, tổng hệ số là số không
  đơn vị. Câu chọn công thức có 4 phương án.
- **Quy ước:** nguyên tử khối làm tròn như sách (Cl = 35,5), mỗi câu ghi rõ nguyên tử khối cần dùng;
  N_A = 6,022.10^23; 1 mol khí ở điều kiện chuẩn (25 °C, 1 bar) chiếm 24,79 L; không khí chứa 20 % thể tích
  oxygen; F = 96 500 C/mol; tên chất theo danh pháp IUPAC như sách mới (sodium, ethanol…).
- **Số liệu:** chọn để đáp án ra số chính xác; chỉ yêu cầu làm tròn khi bản chất bài cho số lẻ (phần trăm,
  K_C, điện phân).

## Lớp 7

### Cấu tạo nguyên tử (proton, neutron, electron)

Mã `c7.atom_structure` · Học kì 1 · Vững sau ít nhất 8 câu · Nền Toán: Phép tính với số nguyên

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Nguyên tử sodium (Na) có 11 proton và số khối là 23. Hạt nhân có bao nhiêu neutron? | 12 | Số neutron = số khối − số proton |
| 1 · làm quen | Nguyên tử lithium (Li) có 3 proton và số khối là 7. Hạt nhân có bao nhiêu neutron? | 4 | Số neutron = số khối − số proton |
| 2 · cơ bản | Nguyên tử iron có tổng số proton, neutron và electron là 82; số neutron là 30. Nguyên tử này có bao nhiêu proton? | 26 | Tổng số hạt = 2p + n (vì số electron = số proton) |
| 2 · cơ bản | Nguyên tử argon có tổng số proton, neutron và electron là 58; số neutron là 22. Nguyên tử này có bao nhiêu proton? | 18 | Tổng số hạt = 2p + n (vì số electron = số proton) |
| 3 · nâng cao | Nguyên tử X có tổng số hạt proton, neutron và electron là 58, trong đó số hạt mang điện nhiều hơn số hạt không mang điện là 18. Số proton của X là bao nhiêu? | 19 | 2p + n = tổng; 2p − n = hiệu ⇒ p = (tổng + hiệu) : 4 |
| 3 · nâng cao | Nguyên tử X có tổng số hạt proton, neutron và electron là 30, trong đó số hạt mang điện nhiều hơn số hạt không mang điện là 10. Số proton của X là bao nhiêu? | 10 | 2p + n = tổng; 2p − n = hiệu ⇒ p = (tổng + hiệu) : 4 |

### Khối lượng phân tử (amu)

Mã `c7.molecular_mass` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Cấu tạo nguyên tử (proton, neutron, electron) · Nền Toán: Nhân, chia số thập phân

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính khối lượng phân tử của HCl. (Cho H = 1; Cl = 35,5.) | 36,5 amu | Khối lượng phân tử = tổng khối lượng các nguyên tử trong phân tử |
| 1 · làm quen | Tính khối lượng phân tử của N₂. (Cho N = 14.) | 28 amu | Khối lượng phân tử = tổng khối lượng các nguyên tử trong phân tử |
| 2 · cơ bản | Tính khối lượng phân tử của H₂SO₄. (Cho H = 1; S = 32; O = 16.) | 98 amu | Khối lượng phân tử = tổng khối lượng các nguyên tử trong phân tử |
| 2 · cơ bản | Tính khối lượng phân tử của H₂SO₄. (Cho H = 1; S = 32; O = 16.) | 98 amu | Khối lượng phân tử = tổng khối lượng các nguyên tử trong phân tử |
| 3 · nâng cao | Tính khối lượng phân tử của Cu(NO₃)₂. (Cho Cu = 64; N = 14; O = 16.) | 188 amu | Nhân khối lượng cả nhóm trong ngoặc (hoặc phân tử nước kết tinh) với chỉ số |
| 3 · nâng cao | Tính khối lượng phân tử của Ca₃(PO₄)₂. (Cho Ca = 40; P = 31; O = 16.) | 310 amu | Nhân khối lượng cả nhóm trong ngoặc (hoặc phân tử nước kết tinh) với chỉ số |

### Tính hoá trị của nguyên tố trong hợp chất

Mã `c7.valence` · Học kì 1 · Vững sau ít nhất 8 câu · Nền Toán: Ước chung lớn nhất, bội chung nhỏ nhất

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Trong hợp chất ZnO, O có hoá trị II. Tính hoá trị của Zn (viết bằng số, ví dụ 3). | 2 | a·x = b·y: hoá trị × chỉ số của nguyên tố = hoá trị × chỉ số của nhóm còn lại |
| 1 · làm quen | Trong hợp chất CuO, O có hoá trị II. Tính hoá trị của Cu (viết bằng số, ví dụ 3). | 2 | a·x = b·y: hoá trị × chỉ số của nguyên tố = hoá trị × chỉ số của nhóm còn lại |
| 2 · cơ bản | Trong hợp chất Ca(OH)₂, nhóm OH có hoá trị I. Tính hoá trị của Ca (viết bằng số, ví dụ 3). | 2 | a·x = b·y: hoá trị × chỉ số của nguyên tố = hoá trị × chỉ số của nhóm còn lại |
| 2 · cơ bản | Trong hợp chất BaCl₂, Cl có hoá trị I. Tính hoá trị của Ba (viết bằng số, ví dụ 3). | 2 | a·x = b·y: hoá trị × chỉ số của nguyên tố = hoá trị × chỉ số của nhóm còn lại |
| 3 · nâng cao | Trong hợp chất FePO₄, nhóm PO₄ có hoá trị III. Tính hoá trị của Fe (viết bằng số, ví dụ 3). | 3 | a·x = b·y: hoá trị × chỉ số của nguyên tố = hoá trị × chỉ số của nhóm còn lại |
| 3 · nâng cao | Trong hợp chất Mg₃(PO₄)₂, nhóm PO₄ có hoá trị III. Tính hoá trị của Mg (viết bằng số, ví dụ 3). | 2 | a·x = b·y: hoá trị × chỉ số của nguyên tố = hoá trị × chỉ số của nhóm còn lại |

### Lập công thức hoá học theo hoá trị

Mã `c7.formula_from_valence` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Tính hoá trị của nguyên tố trong hợp chất · Nền Toán: Ước chung lớn nhất, bội chung nhỏ nhất

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Chọn công thức hoá học đúng của hợp chất tạo bởi Zn (hoá trị II) và oxygen (hoá trị II). A. ZnO₂  B. Zn₂O₂  C. ZnO  D. Zn₃O₂ | ZnO | Quy tắc hoá trị: chỉ số tỉ lệ nghịch với hoá trị (lấy bội chung nhỏ nhất) |
| 1 · làm quen | Chọn công thức hoá học đúng của hợp chất tạo bởi K (hoá trị I) và oxygen (hoá trị II). A. K₃O₂  B. K₂O  C. K₃O  D. K₂O₃ | K₂O | Quy tắc hoá trị: chỉ số tỉ lệ nghịch với hoá trị (lấy bội chung nhỏ nhất) |
| 2 · cơ bản | Chọn công thức hoá học đúng của hợp chất tạo bởi Fe (hoá trị III) và nhóm OH (hoá trị I). A. Fe(OH)₃  B. Fe₃(OH)₂  C. FeOH  D. Fe₃OH | Fe(OH)₃ | Quy tắc hoá trị: chỉ số tỉ lệ nghịch với hoá trị (lấy bội chung nhỏ nhất) |
| 2 · cơ bản | Chọn công thức hoá học đúng của hợp chất tạo bởi Cu (hoá trị II) và nguyên tố Cl (hoá trị I). A. CuCl₂  B. Cu₃Cl₂  C. Cu₂Cl₃  D. Cu₂Cl | CuCl₂ | Quy tắc hoá trị: chỉ số tỉ lệ nghịch với hoá trị (lấy bội chung nhỏ nhất) |
| 3 · nâng cao | Chọn công thức hoá học đúng của hợp chất tạo bởi Ba (hoá trị II) và nhóm SO₄ (hoá trị II). A. BaSO₄  B. Ba₃(SO₄)₂  C. Ba₂SO₄  D. Ba₃SO₄ | BaSO₄ | Quy tắc hoá trị: chỉ số tỉ lệ nghịch với hoá trị (lấy bội chung nhỏ nhất) |
| 3 · nâng cao | Chọn công thức hoá học đúng của hợp chất tạo bởi Fe (hoá trị II) và nhóm PO₄ (hoá trị III). A. Fe₂PO₄  B. FePO₄  C. Fe(PO₄)₃  D. Fe₃(PO₄)₂ | Fe₃(PO₄)₂ | Quy tắc hoá trị: chỉ số tỉ lệ nghịch với hoá trị (lấy bội chung nhỏ nhất) |

### Phần trăm khối lượng nguyên tố trong hợp chất

Mã `c7.percent_by_mass` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Khối lượng phân tử (amu) · Nền Toán: Tỉ số phần trăm. Tìm giá trị phần trăm của một số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính phần trăm khối lượng của nguyên tố S trong hợp chất SO₂. (Cho S = 32; O = 16.) | 50 % | %X = (khối lượng X trong 1 phân tử : khối lượng phân tử) × 100% |
| 1 · làm quen | Tính phần trăm khối lượng của nguyên tố Na trong hợp chất NaCl. (Cho Na = 23; Cl = 35,5.) (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 39,32 % | %X = (khối lượng X trong 1 phân tử : khối lượng phân tử) × 100% |
| 2 · cơ bản | Tính phần trăm khối lượng của nguyên tố N trong hợp chất CO(NH₂)₂. (Cho C = 12; O = 16; N = 14; H = 1.) (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 46,67 % | %X = (khối lượng X trong 1 phân tử : khối lượng phân tử) × 100% |
| 2 · cơ bản | Tính phần trăm khối lượng của nguyên tố S trong hợp chất H₂SO₄. (Cho H = 1; S = 32; O = 16.) (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 32,65 % | %X = (khối lượng X trong 1 phân tử : khối lượng phân tử) × 100% |
| 3 · nâng cao | Tính phần trăm khối lượng của nguyên tố N trong hợp chất (NH₄)₂SO₄. (Cho N = 14; H = 1; S = 32; O = 16.) (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 21,21 % | %X = (khối lượng X trong 1 phân tử : khối lượng phân tử) × 100% |
| 3 · nâng cao | Tính phần trăm khối lượng của nguyên tố N trong hợp chất (NH₄)₂SO₄. (Cho N = 14; H = 1; S = 32; O = 16.) (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 21,21 % | %X = (khối lượng X trong 1 phân tử : khối lượng phân tử) × 100% |

## Lớp 8

### Mol và khối lượng mol (n = m/M)

Mã `c8.mole_mass` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Khối lượng phân tử (amu) · Nền Toán: Tỉ lệ thức

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính số mol có trong 272 g CuSO₄. (Cho Cu = 64; S = 32; O = 16.) | 1,7 mol | n = m : M |
| 1 · làm quen | Tính số mol có trong 160 g CuSO₄. (Cho Cu = 64; S = 32; O = 16.) | 1 mol | n = m : M |
| 2 · cơ bản | Tính khối lượng của 1,65 mol H₂SO₄. (Cho H = 1; S = 32; O = 16.) | 161,7 g | m = n · M |
| 2 · cơ bản | Tính khối lượng của 1 mol KMnO₄. (Cho K = 39; Mn = 55; O = 16.) | 158 g | m = n · M |
| 3 · nâng cao | 1 mol một chất có khối lượng 160 g. Tính khối lượng mol của chất đó. | 160 g/mol | M = m : n |
| 3 · nâng cao | 0,95 mol một chất có khối lượng 152 g. Tính khối lượng mol của chất đó. | 160 g/mol | M = m : n |

### Số mol và số nguyên tử, phân tử (hằng số Avogadro)

Mã `c8.mole_particles` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Mol và khối lượng mol (n = m/M) · Nền Toán: Lũy thừa với số mũ tự nhiên

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính số phân tử O₂ có trong 1 mol O₂. (Cho N_A = 6,022.10^23.) (Viết kết quả dạng a.10^n, làm tròn a đến hai chữ số sau dấu phẩy.) | 6,02.10^23 phân tử | N = n · N_A |
| 1 · làm quen | Tính số phân tử CO₂ có trong 1,5 mol CO₂. (Cho N_A = 6,022.10^23.) (Viết kết quả dạng a.10^n, làm tròn a đến hai chữ số sau dấu phẩy.) | 9,03.10^23 phân tử | N = n · N_A |
| 2 · cơ bản | Một lượng H₂O chứa 1,62594.10^24 phân tử. Tính số mol H₂O. (Cho N_A = 6,022.10^23.) | 2,7 mol | n = N : N_A |
| 2 · cơ bản | Một lượng O₂ chứa 2,4088.10^23 phân tử. Tính số mol O₂. (Cho N_A = 6,022.10^23.) | 0,4 mol | n = N : N_A |
| 3 · nâng cao | Tính số phân tử có trong 99,45 g NaCl. (Cho Na = 23; Cl = 35,5; N_A = 6,022.10^23.) (Viết kết quả dạng a.10^n, làm tròn a đến hai chữ số sau dấu phẩy.) | 1,02.10^24 phân tử | n = m : M, rồi N = n · N_A |
| 3 · nâng cao | Tính số nguyên tử có trong 76,8 g Cu. (Cho Cu = 64; N_A = 6,022.10^23.) (Viết kết quả dạng a.10^n, làm tròn a đến hai chữ số sau dấu phẩy.) | 7,23.10^23 nguyên tử | n = m : M, rồi N = n · N_A |

### Thể tích chất khí ở điều kiện chuẩn (24,79 L/mol)

Mã `c8.gas_volume` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Mol và khối lượng mol (n = m/M) · Nền Toán: Nhân, chia số thập phân

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính thể tích của 1,2 mol khí O₂ ở điều kiện chuẩn (25 °C, 1 bar). | 29,748 L | V = n · 24,79 |
| 1 · làm quen | Tính thể tích của 1,15 mol khí SO₂ ở điều kiện chuẩn (25 °C, 1 bar). | 28,5085 L | V = n · 24,79 |
| 2 · cơ bản | Tính thể tích của 53,25 g khí Cl₂ ở điều kiện chuẩn (25 °C, 1 bar). (Cho Cl = 35,5.) | 18,5925 L | n = m : M, rồi V = n · 24,79 |
| 2 · cơ bản | Tính thể tích của 32,3 g khí NH₃ ở điều kiện chuẩn (25 °C, 1 bar). (Cho N = 14; H = 1.) | 47,101 L | n = m : M, rồi V = n · 24,79 |
| 3 · nâng cao | Tính khối lượng của 26,0295 L khí CH₄ ở điều kiện chuẩn (25 °C, 1 bar). (Cho C = 12; H = 1.) | 16,8 g | n = V : 24,79, rồi m = n · M |
| 3 · nâng cao | Tính khối lượng của 13,6345 L khí Cl₂ ở điều kiện chuẩn (25 °C, 1 bar). (Cho Cl = 35,5.) | 39,05 g | n = V : 24,79, rồi m = n · M |

### Tỉ khối của chất khí

Mã `c8.gas_density` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Mol và khối lượng mol (n = m/M) · Nền Toán: Tỉ lệ thức

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính tỉ khối của khí H₂ đối với khí CH₄. (Cho H = 1; C = 12.) | 0,125 | d(A/B) = M_A : M_B |
| 1 · làm quen | Tính tỉ khối của khí Cl₂ đối với khí He. (Cho Cl = 35,5; He = 4.) | 17,75 | d(A/B) = M_A : M_B |
| 2 · cơ bản | Tính tỉ khối của khí CO₂ đối với không khí (lấy M không khí = 29 g/mol). (Cho C = 12; O = 16.) (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 1,52 | d(A/kk) = M_A : 29 |
| 2 · cơ bản | Tính tỉ khối của khí NH₃ đối với không khí (lấy M không khí = 29 g/mol). (Cho N = 14; H = 1.) (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 0,59 | d(A/kk) = M_A : 29 |
| 3 · nâng cao | Khí X có tỉ khối đối với khí He là 11. Tính khối lượng mol của X. (Cho He = 4.) | 44 g/mol | M_X = d · M_chuẩn |
| 3 · nâng cao | Khí X có tỉ khối đối với khí He là 7. Tính khối lượng mol của X. (Cho He = 4.) | 28 g/mol | M_X = d · M_chuẩn |

### Định luật bảo toàn khối lượng

Mã `c8.conservation_of_mass` · Học kì 1 · Vững sau ít nhất 8 câu · Nền Toán: Phương trình bậc nhất một ẩn

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Cho phản ứng: CaCO₃ → CaO + CO₂. Biết khối lượng các chất tham gia và tạo thành gồm 10 g CaCO₃, 5,6 g CaO. Tính khối lượng CO₂. | 4,4 g | Tổng khối lượng các chất tham gia = tổng khối lượng các chất sản phẩm |
| 1 · làm quen | Cho phản ứng: Fe + CuSO₄ → FeSO₄ + Cu. Biết khối lượng các chất tham gia và tạo thành gồm 56 g Fe, 160 g CuSO₄, 64 g Cu. Tính khối lượng FeSO₄. | 152 g | Tổng khối lượng các chất tham gia = tổng khối lượng các chất sản phẩm |
| 2 · cơ bản | Đốt cháy hoàn toàn 84 g Fe trong khí oxygen, thu được 116 g Fe₃O₄. Tính khối lượng oxygen đã phản ứng. | 32 g | m_oxygen = m_oxide − m_kim loại |
| 2 · cơ bản | Đốt cháy hoàn toàn 48,6 g Al trong khí oxygen, thu được 91,8 g Al₂O₃. Tính khối lượng oxygen đã phản ứng. | 43,2 g | m_oxygen = m_oxide − m_kim loại |
| 3 · nâng cao | Cho 7,2 g Mg tác dụng vừa đủ với dung dịch chứa 21,9 g HCl, thu được muối MgCl₂ và 7,437 L khí H₂ (ở điều kiện chuẩn). Tính khối lượng muối thu được. (Cho H = 1.) | 28,5 g | n_H₂ = V : 24,79; m_muối = m_kim loại + m_HCl − m_H₂ |
| 3 · nâng cao | Cho 2,8 g Fe tác dụng vừa đủ với dung dịch chứa 3,65 g HCl, thu được muối FeCl₂ và 1,2395 L khí H₂ (ở điều kiện chuẩn). Tính khối lượng muối thu được. (Cho H = 1.) | 6,35 g | n_H₂ = V : 24,79; m_muối = m_kim loại + m_HCl − m_H₂ |

### Lập và cân bằng phương trình hoá học

Mã `c8.balance_equation` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Lập công thức hoá học theo hoá trị · Nền Toán: Ước chung lớn nhất, bội chung nhỏ nhất

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Cân bằng phương trình hoá học: Fe + HCl → FeCl₂ + H₂. Với các hệ số là số nguyên tối giản, hệ số của HCl là bao nhiêu? | 2 | Số nguyên tử mỗi nguyên tố ở hai vế phải bằng nhau |
| 1 · làm quen | Cân bằng phương trình hoá học: Mg + HCl → MgCl₂ + H₂. Với các hệ số là số nguyên tối giản, hệ số của HCl là bao nhiêu? | 2 | Số nguyên tử mỗi nguyên tố ở hai vế phải bằng nhau |
| 2 · cơ bản | Cân bằng phương trình hoá học: Fe + HCl → FeCl₂ + H₂. Tính tổng các hệ số (số nguyên tối giản) của phương trình. | 5 | Phương trình đã cân bằng: Fe + 2HCl → FeCl₂ + H₂ |
| 2 · cơ bản | Cân bằng phương trình hoá học: KMnO₄ → K₂MnO₄ + MnO₂ + O₂. Tính tổng các hệ số (số nguyên tối giản) của phương trình. | 5 | Phương trình đã cân bằng: 2KMnO₄ → K₂MnO₄ + MnO₂ + O₂ |
| 3 · nâng cao | Cân bằng phương trình hoá học: Al + H₂SO₄ → Al₂(SO₄)₃ + H₂. Tính tổng các hệ số (số nguyên tối giản) của phương trình. | 9 | Phương trình đã cân bằng: 2Al + 3H₂SO₄ → Al₂(SO₄)₃ + 3H₂ |
| 3 · nâng cao | Cân bằng phương trình hoá học: C₂H₄ + O₂ → CO₂ + H₂O. Tính tổng các hệ số (số nguyên tối giản) của phương trình. | 8 | Phương trình đã cân bằng: C₂H₄ + 3O₂ → 2CO₂ + 2H₂O |

### Tính khối lượng chất theo phương trình hoá học

Mã `c8.stoich_mass` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Mol và khối lượng mol (n = m/M), Lập và cân bằng phương trình hoá học · Nền Toán: Tỉ lệ thức

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Cho phản ứng: CaCO₃ → CaO + CO₂. Biết có 50 g CaCO₃ phản ứng hết. Tính khối lượng CaO tạo thành. (Cho Ca = 40; C = 12; O = 16.) | 28 g | n_CaCO3 = m : M; n_CaO = n_CaCO3 × 1/1; m = n · M |
| 1 · làm quen | Cho phản ứng: Fe + 2HCl → FeCl₂ + H₂. Biết có 19,6 g Fe phản ứng hết. Tính khối lượng FeCl₂ tạo thành. (Cho Fe = 56; Cl = 35,5.) | 44,45 g | n_Fe = m : M; n_FeCl2 = n_Fe × 1/1; m = n · M |
| 2 · cơ bản | Cho phản ứng: CuSO₄ + 2NaOH → Cu(OH)₂ + Na₂SO₄. Biết có 16 g CuSO₄ phản ứng hết. Tính khối lượng Cu(OH)₂ tạo thành. (Cho Cu = 64; S = 32; O = 16; H = 1.) | 9,8 g | n_CuSO4 = m : M; n_Cu(OH)2 = n_CuSO4 × 1/1; m = n · M |
| 2 · cơ bản | Cho phản ứng: 2Al + 6HCl → 2AlCl₃ + 3H₂. Biết có 10,95 g HCl phản ứng hết. Tính khối lượng Al đã phản ứng. (Cho H = 1; Cl = 35,5; Al = 27.) | 2,7 g | n_HCl = m : M; n_Al = n_HCl × 2/6; m = n · M |
| 3 · nâng cao | Cho phản ứng: 2Al + 6HCl → 2AlCl₃ + 3H₂. Biết có 120,15 g AlCl₃ tạo thành. Tính khối lượng Al đã phản ứng. (Cho Al = 27; Cl = 35,5.) | 24,3 g | n_AlCl3 = m : M; n_Al = n_AlCl3 × 2/2; m = n · M |
| 3 · nâng cao | Cho phản ứng: CaCO₃ + 2HCl → CaCl₂ + CO₂ + H₂O. Biết có 11,1 g CaCl₂ tạo thành. Tính khối lượng HCl đã phản ứng. (Cho Ca = 40; Cl = 35,5; H = 1.) | 7,3 g | n_CaCl2 = m : M; n_HCl = n_CaCl2 × 2/1; m = n · M |

### Tính thể tích chất khí theo phương trình hoá học

Mã `c8.stoich_gas` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Tính khối lượng chất theo phương trình hoá học, Thể tích chất khí ở điều kiện chuẩn (24,79 L/mol) · Nền Toán: Tỉ lệ thức

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Cho phản ứng: 2KMnO₄ → K₂MnO₄ + MnO₂ + O₂. Biết có 59,1 g K₂MnO₄ tạo thành. Tính thể tích khí O₂ (ở điều kiện chuẩn) tạo thành. (Cho K = 39; Mn = 55; O = 16.) | 7,437 L | n_K2MnO4 = m : M; n_O2 = n_K2MnO4 × 1/1; V = n · 24,79 |
| 1 · làm quen | Cho phản ứng: Fe + 2HCl → FeCl₂ + H₂. Biết có 16,8 g Fe phản ứng hết. Tính thể tích khí H₂ (ở điều kiện chuẩn) tạo thành. (Cho Fe = 56.) | 7,437 L | n_Fe = m : M; n_H2 = n_Fe × 1/1; V = n · 24,79 |
| 2 · cơ bản | Cho phản ứng: Zn + 2HCl → ZnCl₂ + H₂. Biết có 26 g Zn phản ứng hết. Tính thể tích khí H₂ (ở điều kiện chuẩn) tạo thành. (Cho Zn = 65.) | 9,916 L | n_Zn = m : M; n_H2 = n_Zn × 1/1; V = n · 24,79 |
| 2 · cơ bản | Cho phản ứng: 2KClO₃ → 2KCl + 3O₂. Biết có 29,8 g KCl tạo thành. Tính thể tích khí O₂ (ở điều kiện chuẩn) tạo thành. (Cho K = 39; Cl = 35,5.) | 14,874 L | n_KCl = m : M; n_O2 = n_KCl × 3/2; V = n · 24,79 |
| 3 · nâng cao | Cho phản ứng: S + O₂ → SO₂. Biết có 7,437 L khí O₂ (ở điều kiện chuẩn) phản ứng hết. Tính khối lượng S đã phản ứng. (Cho S = 32.) | 9,6 g | n_O2 = V : 24,79; n_S = n_O2 × 1/1; m = n · M |
| 3 · nâng cao | Cho phản ứng: 2Mg + O₂ → 2MgO. Biết có 12,395 L khí O₂ (ở điều kiện chuẩn) phản ứng hết. Tính khối lượng MgO tạo thành. (Cho Mg = 24; O = 16.) | 40 g | n_O2 = V : 24,79; n_MgO = n_O2 × 2/1; m = n · M |

### Bài toán chất dư (chất phản ứng hết, chất còn dư)

Mã `c8.limiting_reagent` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Tính khối lượng chất theo phương trình hoá học · Nền Toán: Tỉ lệ thức

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Cho 10,4 g BaCl₂ và 34,3 g H₂SO₄ phản ứng với nhau theo phương trình BaCl₂ + H₂SO₄ → BaSO₄ + 2HCl. Chất nào còn dư sau phản ứng? (Cho Ba = 137; Cl = 35,5; H = 1; S = 32; O = 16.) A. Không xác định được  B. Cả hai chất đều hết  C. BaCl₂  D. H₂SO₄ | H₂SO₄ | So sánh n_A : hệ số A với n_B : hệ số B; tỉ số lớn hơn là chất dư |
| 1 · làm quen | Cho 5,6 g Fe và 32 g CuSO₄ phản ứng với nhau theo phương trình Fe + CuSO₄ → FeSO₄ + Cu. Chất nào còn dư sau phản ứng? (Cho Fe = 56; Cu = 64; S = 32; O = 16.) A. Cả hai chất đều hết  B. Fe  C. CuSO₄  D. Không xác định được | CuSO₄ | So sánh n_A : hệ số A với n_B : hệ số B; tỉ số lớn hơn là chất dư |
| 2 · cơ bản | Cho 37,2 g P và 24,79 L khí O₂ (ở điều kiện chuẩn) phản ứng hoàn toàn theo phương trình 4P + 5O₂ → 2P₂O₅. Tính khối lượng P₂O₅ thu được. (Cho P = 31; O = 16.) | 56,8 g | Tính theo chất phản ứng hết (tỉ số n : hệ số nhỏ hơn) |
| 2 · cơ bản | Cho 62 g P và 30,9875 L khí O₂ (ở điều kiện chuẩn) phản ứng hoàn toàn theo phương trình 4P + 5O₂ → 2P₂O₅. Tính khối lượng P₂O₅ thu được. (Cho P = 31; O = 16.) | 71 g | Tính theo chất phản ứng hết (tỉ số n : hệ số nhỏ hơn) |
| 3 · nâng cao | Cho 22,4 g Fe và 8 g CuSO₄ phản ứng hoàn toàn theo phương trình Fe + CuSO₄ → FeSO₄ + Cu. Tính khối lượng Fe còn dư. (Cho Fe = 56; Cu = 64; S = 32; O = 16.) | 19,6 g | n dư = n ban đầu − n phản ứng (tính theo chất hết) |
| 3 · nâng cao | Cho 10 g NaOH và 5,475 g HCl phản ứng hoàn toàn theo phương trình NaOH + HCl → NaCl + H₂O. Tính khối lượng NaOH còn dư. (Cho Na = 23; O = 16; H = 1; Cl = 35,5.) | 4 g | n dư = n ban đầu − n phản ứng (tính theo chất hết) |

### Hiệu suất phản ứng

Mã `c8.reaction_yield` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Tính khối lượng chất theo phương trình hoá học · Nền Toán: Tỉ số phần trăm. Tìm giá trị phần trăm của một số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Theo tính toán lí thuyết, một phản ứng tạo ra 60 g sản phẩm, nhưng thực tế chỉ thu được 54 g. Tính hiệu suất phản ứng. | 90 % | H = m_thực tế : m_lí thuyết × 100% |
| 1 · làm quen | Theo tính toán lí thuyết, một phản ứng tạo ra 115 g sản phẩm, nhưng thực tế chỉ thu được 69 g. Tính hiệu suất phản ứng. | 60 % | H = m_thực tế : m_lí thuyết × 100% |
| 2 · cơ bản | Từ 72 g CuO, theo phản ứng CuO + H₂ → Cu + H₂O, thu được 54,72 g Cu. Tính hiệu suất phản ứng. (Cho Cu = 64; O = 16.) | 95 % | m_lí thuyết theo phương trình, rồi H = m_thực tế : m_lí thuyết × 100% |
| 2 · cơ bản | Từ 64 g Fe₂O₃, theo phản ứng Fe₂O₃ + 3CO → 2Fe + 3CO₂, thu được 26,88 g Fe. Tính hiệu suất phản ứng. (Cho Fe = 56; O = 16.) | 60 % | m_lí thuyết theo phương trình, rồi H = m_thực tế : m_lí thuyết × 100% |
| 3 · nâng cao | Cho 48 g Fe₂O₃ phản ứng theo phương trình Fe₂O₃ + 3CO → 2Fe + 3CO₂ với hiệu suất 90%. Tính khối lượng Fe thu được. (Cho Fe = 56; O = 16.) | 30,24 g | m_thực tế = m_lí thuyết × H : 100 |
| 3 · nâng cao | Cho 64,2 g Fe(OH)₃ phản ứng theo phương trình 2Fe(OH)₃ → Fe₂O₃ + 3H₂O với hiệu suất 70%. Tính khối lượng Fe₂O₃ thu được. (Cho Fe = 56; O = 16; H = 1.) | 33,6 g | m_thực tế = m_lí thuyết × H : 100 |

### Độ tan của chất trong nước

Mã `c8.solubility` · Học kì 1 · Vững sau ít nhất 8 câu · Nền Toán: Tỉ lệ thức

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Ở 25 °C, hoà tan tối đa 132 g NaNO₃ vào 150 g nước thì được dung dịch bão hoà. Tính độ tan của NaNO₃ ở nhiệt độ đó (số gam chất tan trong 100 g nước). | 88 g | S = m_chất tan : m_nước × 100 |
| 1 · làm quen | Ở 25 °C, hoà tan tối đa 136 g KCl vào 400 g nước thì được dung dịch bão hoà. Tính độ tan của KCl ở nhiệt độ đó (số gam chất tan trong 100 g nước). | 34 g | S = m_chất tan : m_nước × 100 |
| 2 · cơ bản | Độ tan của KCl ở 25 °C là 34 g. Tính khối lượng KCl tối đa tan được trong 350 g nước ở nhiệt độ đó. | 119 g | m_chất tan = S × m_nước : 100 |
| 2 · cơ bản | Độ tan của CuSO₄ ở 25 °C là 20 g. Tính khối lượng CuSO₄ tối đa tan được trong 250 g nước ở nhiệt độ đó. | 50 g | m_chất tan = S × m_nước : 100 |
| 3 · nâng cao | Độ tan của CuSO₄ ở 25 °C là 20 g. Tính nồng độ phần trăm của dung dịch CuSO₄ bão hoà ở nhiệt độ đó. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 16,67 % | C% = S : (100 + S) × 100% |
| 3 · nâng cao | Độ tan của KBr ở 25 °C là 65 g. Tính nồng độ phần trăm của dung dịch KBr bão hoà ở nhiệt độ đó. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 39,39 % | C% = S : (100 + S) × 100% |

### Nồng độ phần trăm (C%)

Mã `c8.mass_concentration` · Học kì 1 · Vững sau ít nhất 8 câu · Nền Toán: Tỉ số phần trăm. Tìm giá trị phần trăm của một số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Hoà tan 60 g đường vào nước được 500 g dung dịch. Tính nồng độ phần trăm của dung dịch. | 12 % | C% = m_ct : m_dd × 100% |
| 1 · làm quen | Hoà tan 30 g NaOH vào nước được 200 g dung dịch. Tính nồng độ phần trăm của dung dịch. | 15 % | C% = m_ct : m_dd × 100% |
| 2 · cơ bản | Hoà tan 25 g đường vào 75 g nước. Tính nồng độ phần trăm của dung dịch. | 25 % | m_dd = m_ct + m_nước; C% = m_ct : m_dd × 100% |
| 2 · cơ bản | Hoà tan 32 g KCl vào 168 g nước. Tính nồng độ phần trăm của dung dịch. | 16 % | m_dd = m_ct + m_nước; C% = m_ct : m_dd × 100% |
| 3 · nâng cao | Tính khối lượng nước cần dùng để pha 50 g dung dịch KCl 10% từ KCl và nước. | 45 g | m_ct = C% × m_dd : 100; m_nước = m_dd − m_ct |
| 3 · nâng cao | Tính khối lượng nước cần dùng để pha 200 g dung dịch KCl 25% từ KCl và nước. | 150 g | m_ct = C% × m_dd : 100; m_nước = m_dd − m_ct |

### Nồng độ mol (CM = n/V)

Mã `c8.molar_concentration` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Mol và khối lượng mol (n = m/M) · Nền Toán: Tỉ lệ thức

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Hoà tan 0,025 mol CuSO₄ vào nước được 0,25 L dung dịch. Tính nồng độ mol của dung dịch. | 0,1 M | C_M = n : V (V tính bằng lít) |
| 1 · làm quen | Hoà tan 0,1 mol KNO₃ vào nước được 0,5 L dung dịch. Tính nồng độ mol của dung dịch. | 0,2 M | C_M = n : V (V tính bằng lít) |
| 2 · cơ bản | Hoà tan 39,2 g H₂SO₄ vào nước được 800 mL dung dịch. Tính nồng độ mol của dung dịch. (Cho H = 1; S = 32; O = 16.) | 0,5 M | n = m : M; đổi mL sang L; C_M = n : V |
| 2 · cơ bản | Hoà tan 11,7 g NaCl vào nước được 100 mL dung dịch. Tính nồng độ mol của dung dịch. (Cho Na = 23; Cl = 35,5.) | 2 M | n = m : M; đổi mL sang L; C_M = n : V |
| 3 · nâng cao | Cần bao nhiêu gam CuSO₄ để pha 250 mL dung dịch CuSO₄ 1,5 M? (Cho Cu = 64; S = 32; O = 16.) | 60 g | n = C_M · V; m = n · M |
| 3 · nâng cao | Cần bao nhiêu gam KOH để pha 250 mL dung dịch KOH 0,25 M? (Cho K = 39; O = 16; H = 1.) | 3,5 g | n = C_M · V; m = n · M |

### Pha loãng và trộn dung dịch

Mã `c8.dilution_mixing` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Nồng độ phần trăm (C%), Nồng độ mol (CM = n/V) · Nền Toán: Phương trình bậc nhất một ẩn

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Cần thêm bao nhiêu mL nước vào 250 mL dung dịch NaCl 3 M để được dung dịch NaCl 0,5 M? | 1250 mL | C₁V₁ = C₂V₂; V_nước = V₂ − V₁ |
| 1 · làm quen | Cần thêm bao nhiêu mL nước vào 200 mL dung dịch NaCl 2 M để được dung dịch NaCl 0,1 M? | 3800 mL | C₁V₁ = C₂V₂; V_nước = V₂ − V₁ |
| 2 · cơ bản | Cần thêm bao nhiêu gam nước vào 80 g dung dịch NaOH 40% để được dung dịch NaOH 10%? | 240 g | m_ct không đổi: m₁·C₁ = m₂·C₂; m_nước = m₂ − m₁ |
| 2 · cơ bản | Cần thêm bao nhiêu gam nước vào 120 g dung dịch NaOH 20% để được dung dịch NaOH 10%? | 120 g | m_ct không đổi: m₁·C₁ = m₂·C₂; m_nước = m₂ − m₁ |
| 3 · nâng cao | Trộn 250 mL dung dịch HCl 0,2 M với 200 mL dung dịch HCl 1,5 M. Tính nồng độ mol của dung dịch thu được (coi thể tích dung dịch bằng tổng hai thể tích). (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 0,78 M | C = (C₁V₁ + C₂V₂) : (V₁ + V₂) |
| 3 · nâng cao | Trộn 250 mL dung dịch HCl 1 M với 300 mL dung dịch HCl 0,1 M. Tính nồng độ mol của dung dịch thu được (coi thể tích dung dịch bằng tổng hai thể tích). (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 0,51 M | C = (C₁V₁ + C₂V₂) : (V₁ + V₂) |

## Lớp 9

### Kim loại tác dụng với acid

Mã `c9.metal_acid` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Tính thể tích chất khí theo phương trình hoá học · Nền Toán: Tỉ lệ thức

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Cho 5,6 g Fe tác dụng hết với dung dịch HCl. Tính thể tích khí H₂ thu được ở điều kiện chuẩn. (Cho Fe = 56.) | 2,479 L | Fe + 2HCl → FeCl₂ + H₂; V = n_H₂ · 24,79 |
| 1 · làm quen | Cho 13 g Zn tác dụng hết với dung dịch HCl. Tính thể tích khí H₂ thu được ở điều kiện chuẩn. (Cho Zn = 65.) | 4,958 L | Zn + 2HCl → ZnCl₂ + H₂; V = n_H₂ · 24,79 |
| 2 · cơ bản | Để thu được 11,1555 L khí H₂ (ở điều kiện chuẩn) cần cho bao nhiêu gam Mg tác dụng với dung dịch HCl dư? (Cho Mg = 24.) | 10,8 g | Mg + 2HCl → MgCl₂ + H₂; n_kim loại theo tỉ lệ phương trình |
| 2 · cơ bản | Để thu được 7,437 L khí H₂ (ở điều kiện chuẩn) cần cho bao nhiêu gam Fe tác dụng với dung dịch HCl dư? (Cho Fe = 56.) | 16,8 g | Fe + 2HCl → FeCl₂ + H₂; n_kim loại theo tỉ lệ phương trình |
| 3 · nâng cao | Hoà tan hoàn toàn 5,6 g một kim loại R (hoá trị II) bằng dung dịch HCl dư, thu được 2,479 L khí H₂ (ở điều kiện chuẩn). R là kim loại nào? (Cho Mg = 24; Ca = 40; Fe = 56; Zn = 65; Cu = 64.) A. Fe  B. Cu  C. Mg  D. Ca | Fe | n_R = n_H₂ = V : 24,79; M_R = m : n |
| 3 · nâng cao | Hoà tan hoàn toàn 25,2 g một kim loại R (hoá trị II) bằng dung dịch HCl dư, thu được 11,1555 L khí H₂ (ở điều kiện chuẩn). R là kim loại nào? (Cho Mg = 24; Ca = 40; Fe = 56; Zn = 65; Cu = 64.) A. Fe  B. Ca  C. Zn  D. Cu | Fe | n_R = n_H₂ = V : 24,79; M_R = m : n |

### Thành phần phần trăm hỗn hợp kim loại

Mã `c9.mixture_percent` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Kim loại tác dụng với acid · Nền Toán: Hệ hai phương trình bậc nhất hai ẩn, Tỉ số phần trăm. Tìm giá trị phần trăm của một số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Cho 18 g hỗn hợp Fe và Cu vào dung dịch HCl dư, thu được 6,1975 L khí H₂ (ở điều kiện chuẩn). Tính phần trăm khối lượng Fe trong hỗn hợp. (Cho Fe = 56; Cu = 64.) (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 77,78 % | Cu không phản ứng với HCl: n_Fe = n_H₂; %Fe = m_Fe : m_hỗn hợp × 100% |
| 1 · làm quen | Cho 41,6 g hỗn hợp Fe và Cu vào dung dịch HCl dư, thu được 7,437 L khí H₂ (ở điều kiện chuẩn). Tính phần trăm khối lượng Fe trong hỗn hợp. (Cho Fe = 56; Cu = 64.) (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 40,38 % | Cu không phản ứng với HCl: n_Fe = n_H₂; %Fe = m_Fe : m_hỗn hợp × 100% |
| 2 · cơ bản | Hoà tan hoàn toàn 12,4 g hỗn hợp Mg và Fe bằng dung dịch HCl dư, thu được 6,1975 L khí H₂ (ở điều kiện chuẩn). Tính phần trăm khối lượng Mg trong hỗn hợp. (Cho Mg = 24; Fe = 56.) (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 9,68 % | Gọi x, y là số mol hai kim loại: hệ phương trình theo khối lượng hỗn hợp và số mol H₂ |
| 2 · cơ bản | Hoà tan hoàn toàn 32,35 g hỗn hợp Mg và Zn bằng dung dịch HCl dư, thu được 18,5925 L khí H₂ (ở điều kiện chuẩn). Tính phần trăm khối lượng Mg trong hỗn hợp. (Cho Mg = 24; Zn = 65.) (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 29,68 % | Gọi x, y là số mol hai kim loại: hệ phương trình theo khối lượng hỗn hợp và số mol H₂ |
| 3 · nâng cao | Hoà tan hoàn toàn 32,2 g hỗn hợp Al và Zn bằng dung dịch HCl dư, thu được 21,69125 L khí H₂ (ở điều kiện chuẩn). Tính phần trăm khối lượng Al trong hỗn hợp. (Cho Al = 27; Zn = 65.) (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 29,35 % | Gọi x, y là số mol hai kim loại: hệ phương trình theo khối lượng hỗn hợp và số mol H₂ |
| 3 · nâng cao | Hoà tan hoàn toàn 9,9 g hỗn hợp Al và Mg bằng dung dịch HCl dư, thu được 11,1555 L khí H₂ (ở điều kiện chuẩn). Tính phần trăm khối lượng Al trong hỗn hợp. (Cho Al = 27; Mg = 24.) (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 27,27 % | Gọi x, y là số mol hai kim loại: hệ phương trình theo khối lượng hỗn hợp và số mol H₂ |

### Độ cồn (độ rượu)

Mã `c9.alcohol_degree` · Học kì 2 · Vững sau ít nhất 8 câu · Nền Toán: Tỉ số phần trăm. Tìm giá trị phần trăm của một số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính thể tích ethanol nguyên chất có trong 200 mL rượu 60°. | 120 mL | V_ethanol = độ rượu × V_dung dịch : 100 |
| 1 · làm quen | Tính thể tích ethanol nguyên chất có trong 200 mL rượu 45°. | 90 mL | V_ethanol = độ rượu × V_dung dịch : 100 |
| 2 · cơ bản | Hoà tan 60 mL ethanol nguyên chất vào nước được 200 mL dung dịch. Tính độ rượu của dung dịch (viết số, ví dụ 40). | 30 | Độ rượu = V_ethanol : V_dung dịch × 100 |
| 2 · cơ bản | Hoà tan 200 mL ethanol nguyên chất vào nước được 1000 mL dung dịch. Tính độ rượu của dung dịch (viết số, ví dụ 40). | 20 | Độ rượu = V_ethanol : V_dung dịch × 100 |
| 3 · nâng cao | Cần thêm bao nhiêu mL nước vào 200 mL rượu 40° để được rượu 30°? (Coi thể tích dung dịch bằng tổng thể tích rượu và nước.) (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 66,67 mL | V_ethanol không đổi: V₂ = V_ethanol × 100 : độ mới; V_nước = V₂ − V₁ |
| 3 · nâng cao | Cần thêm bao nhiêu mL nước vào 200 mL rượu 15° để được rượu 12°? (Coi thể tích dung dịch bằng tổng thể tích rượu và nước.) | 50 mL | V_ethanol không đổi: V₂ = V_ethanol × 100 : độ mới; V_nước = V₂ − V₁ |

### Đốt cháy hydrocarbon (methane, ethylene, acetylene)

Mã `c9.hydrocarbon_combustion` · Học kì 2 · Vững sau ít nhất 8 câu · Cần trước: Tính thể tích chất khí theo phương trình hoá học · Nền Toán: Tỉ lệ thức

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Đốt cháy hoàn toàn 0,15 mol CH₄: CH₄ + 2O₂ → CO₂ + 2H₂O. Tính thể tích khí CO₂ thu được ở điều kiện chuẩn. | 3,7185 L | n_CO₂ theo tỉ lệ phương trình; V = n · 24,79 |
| 1 · làm quen | Đốt cháy hoàn toàn 0,5 mol C₂H₂: 2C₂H₂ + 5O₂ → 4CO₂ + 2H₂O. Tính thể tích khí CO₂ thu được ở điều kiện chuẩn. | 24,79 L | n_CO₂ theo tỉ lệ phương trình; V = n · 24,79 |
| 2 · cơ bản | Đốt cháy hoàn toàn 8 g CH₄. Tính khối lượng nước tạo thành. (Cho C = 12; H = 1; O = 16.) | 18 g | CH₄ + 2O₂ → CO₂ + 2H₂O; m_H₂O = n · 18 |
| 2 · cơ bản | Đốt cháy hoàn toàn 20,8 g C₂H₂. Tính khối lượng nước tạo thành. (Cho C = 12; H = 1; O = 16.) | 14,4 g | 2C₂H₂ + 5O₂ → 4CO₂ + 2H₂O; m_H₂O = n · 18 |
| 3 · nâng cao | Đốt cháy hoàn toàn 10 L khí C₂H₂ cần bao nhiêu lít không khí? (Các thể tích đo ở cùng điều kiện; oxygen chiếm 20% thể tích không khí.) | 125 L | 2C₂H₂ + 5O₂ → 4CO₂ + 2H₂O; V_O₂ theo tỉ lệ thể tích; V_không khí = 5 · V_O₂ |
| 3 · nâng cao | Đốt cháy hoàn toàn 1,5 L khí CH₄ cần bao nhiêu lít không khí? (Các thể tích đo ở cùng điều kiện; oxygen chiếm 20% thể tích không khí.) | 15 L | CH₄ + 2O₂ → CO₂ + 2H₂O; V_O₂ theo tỉ lệ thể tích; V_không khí = 5 · V_O₂ |

## Lớp 10

### Đồng vị và nguyên tử khối trung bình

Mã `c10.isotope_average` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Cấu tạo nguyên tử (proton, neutron, electron) · Nền Toán: Tìm số trung bình cộng, Tỉ số phần trăm. Tìm giá trị phần trăm của một số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Nguyên tố Li có hai đồng vị: ⁶Li chiếm 15% và ⁷Li chiếm 85% số nguyên tử. Tính nguyên tử khối trung bình của Li. | 6,85 | A_tb = (A₁·x₁ + A₂·x₂) : 100 |
| 1 · làm quen | Nguyên tố Br có hai đồng vị: ⁷⁹Br chiếm 21% và ⁸¹Br chiếm 79% số nguyên tử. Tính nguyên tử khối trung bình của Br. | 80,58 | A_tb = (A₁·x₁ + A₂·x₂) : 100 |
| 2 · cơ bản | Magnesium có ba đồng vị: ²⁴Mg (79%), ²⁵Mg (10%) và ²⁶Mg (11%). Tính nguyên tử khối trung bình của magnesium. | 24,32 | A_tb = Σ(A·x) : 100 |
| 2 · cơ bản | Magnesium có ba đồng vị: ²⁴Mg (78%), ²⁵Mg (11%) và ²⁶Mg (11%). Tính nguyên tử khối trung bình của magnesium. | 24,33 | A_tb = Σ(A·x) : 100 |
| 3 · nâng cao | Nguyên tố Cu có hai đồng vị là ⁶³Cu và ⁶⁵Cu; nguyên tử khối trung bình của Cu là 64,8. Tính phần trăm số nguyên tử của đồng vị ⁶³Cu. | 10 % | Gọi x là % của đồng vị thứ nhất: A₁·x + A₂·(100 − x) = 100·A_tb |
| 3 · nâng cao | Nguyên tố Li có hai đồng vị là ⁶Li và ⁷Li; nguyên tử khối trung bình của Li là 6,78. Tính phần trăm số nguyên tử của đồng vị ⁶Li. | 22 % | Gọi x là % của đồng vị thứ nhất: A₁·x + A₂·(100 − x) = 100·A_tb |

### Cấu hình electron, vị trí trong bảng tuần hoàn (Z ≤ 20)

Mã `c10.electron_shells` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Cấu tạo nguyên tử (proton, neutron, electron)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Nguyên tử lithium (Li) có Z = 3. Nguyên tử này có bao nhiêu electron ở lớp ngoài cùng? | 1 | Xếp electron lần lượt vào các lớp 2, 8, 8, … (với Z ≤ 20) |
| 1 · làm quen | Nguyên tử boron (B) có Z = 5. Nguyên tử này có bao nhiêu electron ở lớp ngoài cùng? | 3 | Xếp electron lần lượt vào các lớp 2, 8, 8, … (với Z ≤ 20) |
| 2 · cơ bản | Nguyên tố magnesium có Z = 12. Nguyên tố này nằm ở chu kì mấy trong bảng tuần hoàn? | 3 | Số thứ tự chu kì = số lớp electron |
| 2 · cơ bản | Nguyên tố argon có Z = 18. Nguyên tố này nằm ở chu kì mấy trong bảng tuần hoàn? | 3 | Số thứ tự chu kì = số lớp electron |
| 3 · nâng cao | Nguyên tố calcium có Z = 20. Nguyên tố này thuộc nhóm A số mấy (viết số, ví dụ 2 cho nhóm IIA)? | 2 | Với nguyên tố nhóm A: số thứ tự nhóm = số electron lớp ngoài cùng |
| 3 · nâng cao | Nguyên tố magnesium có Z = 12. Nguyên tố này thuộc nhóm A số mấy (viết số, ví dụ 2 cho nhóm IIA)? | 2 | Với nguyên tố nhóm A: số thứ tự nhóm = số electron lớp ngoài cùng |

### Số oxi hoá

Mã `c10.oxidation_number` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Tính hoá trị của nguyên tố trong hợp chất · Nền Toán: Phép tính với số nguyên

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Xác định số oxi hoá của N trong HNO₃ (viết số có dấu, ví dụ +6 hoặc −2). | 5 | H: +1, O: −2, kim loại nhóm IA: +1, IIA: +2, Al: +3; tổng số oxi hoá bằng điện tích của phân tử/ion |
| 1 · làm quen | Xác định số oxi hoá của N trong NH₃ (viết số có dấu, ví dụ +6 hoặc −2). | -3 | H: +1, O: −2, kim loại nhóm IA: +1, IIA: +2, Al: +3; tổng số oxi hoá bằng điện tích của phân tử/ion |
| 2 · cơ bản | Xác định số oxi hoá của Mn trong K₂MnO₄ (viết số có dấu, ví dụ +6 hoặc −2). | 6 | H: +1, O: −2, kim loại nhóm IA: +1, IIA: +2, Al: +3; tổng số oxi hoá bằng điện tích của phân tử/ion |
| 2 · cơ bản | Xác định số oxi hoá của Cl trong NaClO₄ (viết số có dấu, ví dụ +6 hoặc −2). | 7 | H: +1, O: −2, kim loại nhóm IA: +1, IIA: +2, Al: +3; tổng số oxi hoá bằng điện tích của phân tử/ion |
| 3 · nâng cao | Xác định số oxi hoá của P trong PO₄³⁻ (viết số có dấu, ví dụ +6 hoặc −2). | 5 | H: +1, O: −2, kim loại nhóm IA: +1, IIA: +2, Al: +3; tổng số oxi hoá bằng điện tích của phân tử/ion |
| 3 · nâng cao | Xác định số oxi hoá của C trong CO₃²⁻ (viết số có dấu, ví dụ +6 hoặc −2). | 4 | H: +1, O: −2, kim loại nhóm IA: +1, IIA: +2, Al: +3; tổng số oxi hoá bằng điện tích của phân tử/ion |

### Cân bằng phản ứng oxi hoá – khử

Mã `c10.redox_balance` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Số oxi hoá, Lập và cân bằng phương trình hoá học · Nền Toán: Ước chung lớn nhất, bội chung nhỏ nhất

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Cân bằng phản ứng oxi hoá – khử: Al + Cl₂ → AlCl₃. Với các hệ số là số nguyên tối giản, hệ số của AlCl₃ là bao nhiêu? | 2 | Phương pháp thăng bằng electron. Phương trình đã cân bằng: 2Al + 3Cl₂ → 2AlCl₃ |
| 1 · làm quen | Cân bằng phản ứng oxi hoá – khử: H₂S + O₂ → SO₂ + H₂O. Với các hệ số là số nguyên tối giản, hệ số của H₂O là bao nhiêu? | 2 | Phương pháp thăng bằng electron. Phương trình đã cân bằng: 2H₂S + 3O₂ → 2SO₂ + 2H₂O |
| 2 · cơ bản | Cân bằng phản ứng oxi hoá – khử: MnO₂ + HCl → MnCl₂ + Cl₂ + H₂O. Tính tổng các hệ số (số nguyên tối giản) của phương trình. | 9 | Phương pháp thăng bằng electron. Phương trình đã cân bằng: MnO₂ + 4HCl → MnCl₂ + Cl₂ + 2H₂O |
| 2 · cơ bản | Cân bằng phản ứng oxi hoá – khử: Cu + H₂SO₄ → CuSO₄ + SO₂ + H₂O. Tính tổng các hệ số (số nguyên tối giản) của phương trình. | 7 | Phương pháp thăng bằng electron. Phương trình đã cân bằng: Cu + 2H₂SO₄ → CuSO₄ + SO₂ + 2H₂O |
| 3 · nâng cao | Cân bằng phản ứng oxi hoá – khử: K₂Cr₂O₇ + HCl → KCl + CrCl₃ + Cl₂ + H₂O. Tính tổng các hệ số (số nguyên tối giản) của phương trình. | 29 | Phương pháp thăng bằng electron. Phương trình đã cân bằng: K₂Cr₂O₇ + 14HCl → 2KCl + 2CrCl₃ + 3Cl₂ + 7H₂O |
| 3 · nâng cao | Cân bằng phản ứng oxi hoá – khử: KMnO₄ + HCl → KCl + MnCl₂ + Cl₂ + H₂O. Tính tổng các hệ số (số nguyên tối giản) của phương trình. | 35 | Phương pháp thăng bằng electron. Phương trình đã cân bằng: 2KMnO₄ + 16HCl → 2KCl + 2MnCl₂ + 5Cl₂ + 8H₂O |

### Biến thiên enthalpy theo enthalpy tạo thành

Mã `c10.enthalpy_formation` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Mol và khối lượng mol (n = m/M) · Nền Toán: Phép tính với số nguyên

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính biến thiên enthalpy chuẩn của phản ứng: CaCO₃(s) → CaO(s) + CO₂(g). Enthalpy tạo thành chuẩn (kJ/mol): CaCO₃: −1206,9; CaO: −635,1; CO₂: −393,5; đơn chất có giá trị 0. | 178,3 kJ | Δ_rH° = Σ Δ_fH°(sản phẩm) − Σ Δ_fH°(chất đầu) |
| 1 · làm quen | Tính biến thiên enthalpy chuẩn của phản ứng: C₂H₄(g) + H₂(g) → C₂H₆(g). Enthalpy tạo thành chuẩn (kJ/mol): C₂H₄: 52,5; C₂H₆: −84,7; đơn chất có giá trị 0. | -137,2 kJ | Δ_rH° = Σ Δ_fH°(sản phẩm) − Σ Δ_fH°(chất đầu) |
| 2 · cơ bản | Tính biến thiên enthalpy chuẩn của phản ứng: CH₄(g) + 2O₂(g) → CO₂(g) + 2H₂O(l). Enthalpy tạo thành chuẩn (kJ/mol): CH₄: −74,9; CO₂: −393,5; H₂O(l): −285,8; đơn chất có giá trị 0. | -890,2 kJ | Δ_rH° = Σ Δ_fH°(sản phẩm) − Σ Δ_fH°(chất đầu) |
| 2 · cơ bản | Tính biến thiên enthalpy chuẩn của phản ứng: 2CO(g) + O₂(g) → 2CO₂(g). Enthalpy tạo thành chuẩn (kJ/mol): CO: −110,5; CO₂: −393,5; đơn chất có giá trị 0. | -566 kJ | Δ_rH° = Σ Δ_fH°(sản phẩm) − Σ Δ_fH°(chất đầu) |
| 3 · nâng cao | Cho phản ứng: C₂H₄(g) + 3O₂(g) → 2CO₂(g) + 2H₂O(l). Enthalpy tạo thành chuẩn (kJ/mol): C₂H₄: 52,5; CO₂: −393,5; H₂O(l): −285,8; đơn chất có giá trị 0. Tính nhiệt lượng toả ra khi đốt cháy hoàn toàn 2,8 g C₂H₄ (trả lời bằng số dương). (Cho C = 12; H = 1.) | 141,11 kJ | Tính Δ_rH° cho phương trình, rồi Q = |Δ_rH°| × (số mol : hệ số) |
| 3 · nâng cao | Cho phản ứng: CH₄(g) + 2O₂(g) → CO₂(g) + 2H₂O(l). Enthalpy tạo thành chuẩn (kJ/mol): CH₄: −74,9; CO₂: −393,5; H₂O(l): −285,8; đơn chất có giá trị 0. Tính nhiệt lượng toả ra khi đốt cháy hoàn toàn 4,8 g CH₄ (trả lời bằng số dương). (Cho C = 12; H = 1.) | 267,06 kJ | Tính Δ_rH° cho phương trình, rồi Q = |Δ_rH°| × (số mol : hệ số) |

### Biến thiên enthalpy theo năng lượng liên kết

Mã `c10.bond_energy` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Biến thiên enthalpy theo enthalpy tạo thành · Nền Toán: Phép tính với số nguyên

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính biến thiên enthalpy của phản ứng H₂(g) + F₂(g) → 2HF(g) theo năng lượng liên kết (kJ/mol): H–H: 436; F–F: 159; H–F: 565. | -535 kJ | Δ_rH = Σ E_b(chất đầu) − Σ E_b(sản phẩm) |
| 1 · làm quen | Tính biến thiên enthalpy của phản ứng H₂(g) + Br₂(g) → 2HBr(g) theo năng lượng liên kết (kJ/mol): H–H: 436; Br–Br: 193; H–Br: 366. | -103 kJ | Δ_rH = Σ E_b(chất đầu) − Σ E_b(sản phẩm) |
| 2 · cơ bản | Tính biến thiên enthalpy của phản ứng N₂(g) + 3H₂(g) → 2NH₃(g) theo năng lượng liên kết (kJ/mol): N≡N: 945; H–H: 436; N–H: 391. | -93 kJ | Δ_rH = Σ E_b(chất đầu) − Σ E_b(sản phẩm) |
| 2 · cơ bản | Tính biến thiên enthalpy của phản ứng CH₄(g) + 2O₂(g) → CO₂(g) + 2H₂O(g) theo năng lượng liên kết (kJ/mol): C–H: 413; O=O: 498; C=O: 799; H–O: 467. | -818 kJ | Δ_rH = Σ E_b(chất đầu) − Σ E_b(sản phẩm) |
| 3 · nâng cao | Phản ứng CH₄(g) + Cl₂(g) → CH₃Cl(g) + HCl(g) có Δ_rH = −115 kJ. Biết năng lượng liên kết (kJ/mol): C–H: 413; Cl–Cl: 243; C–Cl: 339. Tính năng lượng của liên kết H–Cl (kJ/mol). | 432 kJ/mol | Δ_rH = Σ E_b(chất đầu) − Σ E_b(sản phẩm), giải tìm liên kết chưa biết |
| 3 · nâng cao | Phản ứng 2H₂(g) + O₂(g) → 2H₂O(g) có Δ_rH = −498 kJ. Biết năng lượng liên kết (kJ/mol): H–H: 436; O=O: 498. Tính năng lượng của liên kết H–O (kJ/mol). | 467 kJ/mol | Δ_rH = Σ E_b(chất đầu) − Σ E_b(sản phẩm), giải tìm liên kết chưa biết |

### Tốc độ trung bình của phản ứng

Mã `c10.reaction_rate` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Nồng độ mol (CM = n/V) · Nền Toán: Tỉ lệ thức

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Cho phản ứng A → B. Ban đầu nồng độ chất A là 0,9 M, sau 40 giây còn 0,4 M. Tính tốc độ trung bình của phản ứng trong khoảng thời gian đó. | 0,0125 M/s | v = −ΔC_A : Δt |
| 1 · làm quen | Cho phản ứng A → B. Ban đầu nồng độ chất A là 1,5 M, sau 100 giây còn 1,2 M. Tính tốc độ trung bình của phản ứng trong khoảng thời gian đó. | 0,003 M/s | v = −ΔC_A : Δt |
| 2 · cơ bản | Cho phản ứng 2N₂O₅(g) → 4NO₂(g) + O₂(g). Sau 5 phút, nồng độ NO₂ tăng thêm 1,08 M. Tính tốc độ trung bình của phản ứng (theo mol/(L.s)). | 9.10^-4 M/s | v = (1/4)·ΔC_NO₂ : Δt; đổi phút sang giây |
| 2 · cơ bản | Cho phản ứng 2N₂O₅(g) → 4NO₂(g) + O₂(g). Sau 1 phút, nồng độ NO₂ tăng thêm 0,216 M. Tính tốc độ trung bình của phản ứng (theo mol/(L.s)). | 9.10^-4 M/s | v = (1/4)·ΔC_NO₂ : Δt; đổi phút sang giây |
| 3 · nâng cao | Cho phản ứng A → B với tốc độ trung bình 0,002 M/s. Ban đầu nồng độ A là 1,4 M. Tính nồng độ A sau 60 giây. | 1,28 M | ΔC = v · Δt; C_sau = C_đầu − ΔC |
| 3 · nâng cao | Cho phản ứng A → B với tốc độ trung bình 0,005 M/s. Ban đầu nồng độ A là 0,7 M. Tính nồng độ A sau 20 giây. | 0,6 M | ΔC = v · Δt; C_sau = C_đầu − ΔC |

### Hệ số nhiệt độ Van't Hoff

Mã `c10.temperature_coefficient` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Tốc độ trung bình của phản ứng · Nền Toán: Lũy thừa với số mũ tự nhiên

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Hệ số nhiệt độ Van't Hoff của một phản ứng là γ = 2. Khi tăng nhiệt độ từ 40 °C lên 70 °C, tốc độ phản ứng tăng bao nhiêu lần? | 8 | v₂ : v₁ = γ^((T₂ − T₁) : 10) |
| 1 · làm quen | Hệ số nhiệt độ Van't Hoff của một phản ứng là γ = 3. Khi tăng nhiệt độ từ 20 °C lên 60 °C, tốc độ phản ứng tăng bao nhiêu lần? | 81 | v₂ : v₁ = γ^((T₂ − T₁) : 10) |
| 2 · cơ bản | Ở 40 °C một phản ứng kết thúc sau 162 phút. Hệ số nhiệt độ γ = 3. Ở 80 °C phản ứng kết thúc sau bao lâu? | 2 phút | t₂ = t₁ : γ^((T₂ − T₁) : 10) |
| 2 · cơ bản | Ở 20 °C một phản ứng kết thúc sau 16 phút. Hệ số nhiệt độ γ = 2. Ở 60 °C phản ứng kết thúc sau bao lâu? | 1 phút | t₂ = t₁ : γ^((T₂ − T₁) : 10) |
| 3 · nâng cao | Khi tăng nhiệt độ từ 25 °C lên 35 °C, tốc độ một phản ứng tăng 2 lần. Tính hệ số nhiệt độ Van't Hoff γ của phản ứng. | 2 | γ^((T₂ − T₁) : 10) = v₂ : v₁ |
| 3 · nâng cao | Khi tăng nhiệt độ từ 30 °C lên 70 °C, tốc độ một phản ứng tăng 16 lần. Tính hệ số nhiệt độ Van't Hoff γ của phản ứng. | 2 | γ^((T₂ − T₁) : 10) = v₂ : v₁ |

## Lớp 11

### Hằng số cân bằng KC

Mã `c11.equilibrium_constant` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Nồng độ mol (CM = n/V) · Nền Toán: Lũy thừa với số mũ tự nhiên

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Cho cân bằng CO(g) + H₂O(g) ⇌ CO₂(g) + H₂(g). Tại trạng thái cân bằng: [CO] = 0,2 M; [H₂O] = 0,15 M; [CO₂] = 0,95 M; [H₂] = 0,6 M. Tính hằng số cân bằng K_C. | 19 | K_C = [CO₂][H₂] : ([CO][H₂O]) |
| 1 · làm quen | Cho cân bằng CO(g) + H₂O(g) ⇌ CO₂(g) + H₂(g). Tại trạng thái cân bằng: [CO] = 0,35 M; [H₂O] = 0,35 M; [CO₂] = 0,3 M; [H₂] = 0,4 M. Tính hằng số cân bằng K_C. (Làm tròn đến 3 chữ số sau dấu phẩy.) | 0,98 | K_C = [CO₂][H₂] : ([CO][H₂O]) |
| 2 · cơ bản | Cho cân bằng N₂O₄(g) ⇌ 2NO₂(g). Tại trạng thái cân bằng: [N₂O₄] = 0,95 M; [NO₂] = 0,4 M. Tính hằng số cân bằng K_C. (Làm tròn đến 3 chữ số sau dấu phẩy.) | 0,168 | K_C = tích nồng độ sản phẩm (mũ hệ số) : tích nồng độ chất đầu (mũ hệ số) |
| 2 · cơ bản | Cho cân bằng 2SO₂(g) + O₂(g) ⇌ 2SO₃(g). Tại trạng thái cân bằng: [SO₂] = 0,65 M; [O₂] = 0,55 M; [SO₃] = 0,6 M. Tính hằng số cân bằng K_C. (Làm tròn đến 3 chữ số sau dấu phẩy.) | 1,549 | K_C = tích nồng độ sản phẩm (mũ hệ số) : tích nồng độ chất đầu (mũ hệ số) |
| 3 · nâng cao | Cho 0,6 mol H₂ và 0,9 mol I₂ vào bình kín dung tích 1 L. Khi đạt cân bằng H₂(g) + I₂(g) ⇌ 2HI(g), trong bình có 0,2 mol HI. Tính hằng số cân bằng K_C. | 0,1 | Lập bảng ban đầu – phản ứng – cân bằng; K_C = [HI]² : ([H₂][I₂]) |
| 3 · nâng cao | Cho 0,5 mol H₂ và 1 mol I₂ vào bình kín dung tích 1 L. Khi đạt cân bằng H₂(g) + I₂(g) ⇌ 2HI(g), trong bình có 0,8 mol HI. Tính hằng số cân bằng K_C. (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 10,67 | Lập bảng ban đầu – phản ứng – cân bằng; K_C = [HI]² : ([H₂][I₂]) |

### pH của dung dịch acid, base mạnh

Mã `c11.ph` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Nồng độ mol (CM = n/V) · Nền Toán: Lũy thừa và lôgarit

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính pH của dung dịch HNO₃ 0,00001 M. | 5 | Acid mạnh: [H⁺] = C; pH = −lg[H⁺] |
| 1 · làm quen | Tính pH của dung dịch HCl 0,00001 M. | 5 | Acid mạnh: [H⁺] = C; pH = −lg[H⁺] |
| 2 · cơ bản | Tính pH của dung dịch NaOH 0,0001 M. | 10 | pH = 14 + lg[OH⁻] |
| 2 · cơ bản | Tính pH của dung dịch NaOH 0,1 M. | 13 | pH = 14 + lg[OH⁻] |
| 3 · nâng cao | Trộn 200 mL dung dịch HCl 0,06 M với 200 mL dung dịch NaOH 0,08 M. Tính pH của dung dịch thu được. | 12 | n_H⁺ và n_OH⁻; chất dư chia cho tổng thể tích; pH = −lg[H⁺] (hoặc 14 + lg[OH⁻]) |
| 3 · nâng cao | Trộn 200 mL dung dịch HCl 0,1 M với 200 mL dung dịch NaOH 0,08 M. Tính pH của dung dịch thu được. | 2 | n_H⁺ và n_OH⁻; chất dư chia cho tổng thể tích; pH = −lg[H⁺] (hoặc 14 + lg[OH⁻]) |

### Lập công thức phân tử hợp chất hữu cơ

Mã `c11.molecular_formula` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Phần trăm khối lượng nguyên tố trong hợp chất, Tỉ khối của chất khí · Nền Toán: Tỉ lệ thức

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Hợp chất hữu cơ X có %C = 85,71%; %H = 14,29%; khối lượng mol phân tử của X là 28 g/mol. Công thức phân tử của X là (Cho C = 12; H = 1; O = 16.) A. C₂H₄  B. C₂H₆  C. CH₄O  D. CH₂O | C₂H₄ | Số C = M·%C : (12·100); số H = M·%H : 100; số O từ phần còn lại |
| 1 · làm quen | Hợp chất hữu cơ X có %C = 85,71%; %H = 14,29%; khối lượng mol phân tử của X là 28 g/mol. Công thức phân tử của X là (Cho C = 12; H = 1; O = 16.) A. C₂H₆  B. C₂H₂  C. CH₄O  D. C₂H₄ | C₂H₄ | Số C = M·%C : (12·100); số H = M·%H : 100; số O từ phần còn lại |
| 2 · cơ bản | Hợp chất hữu cơ X có %C = 54,55%; %H = 9,09%; còn lại là oxygen; khối lượng mol phân tử của X là 88 g/mol. Công thức phân tử của X là (Cho C = 12; H = 1; O = 16.) A. C₃H₆O₂  B. C₅H₁₂  C. C₄H₈O₂  D. C₆H₆ | C₄H₈O₂ | Số C = M·%C : (12·100); số H = M·%H : 100; số O từ phần còn lại |
| 2 · cơ bản | Hợp chất hữu cơ X có %C = 40%; %H = 6,67%; còn lại là oxygen; khối lượng mol phân tử của X là 30 g/mol. Công thức phân tử của X là (Cho C = 12; H = 1; O = 16.) A. C₂H₆  B. C₂H₄  C. CH₂O  D. C₂H₂ | CH₂O | Số C = M·%C : (12·100); số H = M·%H : 100; số O từ phần còn lại |
| 3 · nâng cao | Hợp chất hữu cơ X có %C = 92,31%; %H = 7,69%; tỉ khối hơi của X so với H₂ là 39. Công thức phân tử của X là (Cho C = 12; H = 1; O = 16.) A. C₅H₁₂  B. C₃H₆O₂  C. C₆H₆  D. C₄H₈O₂ | C₆H₆ | Số C = M·%C : (12·100); số H = M·%H : 100; số O từ phần còn lại |
| 3 · nâng cao | Hợp chất hữu cơ X có %C = 85,71%; %H = 14,29%; tỉ khối hơi của X so với H₂ là 21. Công thức phân tử của X là (Cho C = 12; H = 1; O = 16.) A. C₂H₆O  B. C₃H₆  C. C₂H₄O  D. CH₄O | C₃H₆ | Số C = M·%C : (12·100); số H = M·%H : 100; số O từ phần còn lại |

### Đốt cháy alkane

Mã `c11.alkane_combustion` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Đốt cháy hydrocarbon (methane, ethylene, acetylene) · Nền Toán: Phương trình bậc nhất một ẩn

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Đốt cháy hoàn toàn 0,5 mol ethane (C₂H₆). Tính thể tích khí CO₂ thu được ở điều kiện chuẩn. | 24,79 L | CₙH₂ₙ₊₂ + (3n+1)/2 O₂ → nCO₂ + (n+1)H₂O |
| 1 · làm quen | Đốt cháy hoàn toàn 0,35 mol butane (C₄H₁₀). Tính thể tích khí CO₂ thu được ở điều kiện chuẩn. | 34,706 L | CₙH₂ₙ₊₂ + (3n+1)/2 O₂ → nCO₂ + (n+1)H₂O |
| 2 · cơ bản | Đốt cháy hoàn toàn 2,9 g butane (C₄H₁₀). Tính thể tích oxygen cần dùng ở điều kiện chuẩn. (Cho C = 12; H = 1.) (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 8,06 L | n_O₂ = (3n+1)/2 · n_alkane; V = n · 24,79 |
| 2 · cơ bản | Đốt cháy hoàn toàn 7,5 g ethane (C₂H₆). Tính thể tích oxygen cần dùng ở điều kiện chuẩn. (Cho C = 12; H = 1.) (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 21,69 L | n_O₂ = (3n+1)/2 · n_alkane; V = n · 24,79 |
| 3 · nâng cao | Đốt cháy hoàn toàn một alkane X thu được 1,2 mol CO₂ và 1,6 mol H₂O. Phân tử X có bao nhiêu nguyên tử carbon? | 3 | n_alkane = n_H₂O − n_CO₂; số C = n_CO₂ : n_alkane |
| 3 · nâng cao | Đốt cháy hoàn toàn một alkane X thu được 0,6 mol CO₂ và 0,75 mol H₂O. Phân tử X có bao nhiêu nguyên tử carbon? | 4 | n_alkane = n_H₂O − n_CO₂; số C = n_CO₂ : n_alkane |

### Alcohol tác dụng với sodium

Mã `c11.alcohol_sodium` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Tính thể tích chất khí theo phương trình hoá học · Nền Toán: Tỉ lệ thức

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Cho 0,8 mol methanol tác dụng với sodium dư. Tính thể tích khí H₂ thu được ở điều kiện chuẩn. | 9,916 L | 2ROH + 2Na → 2RONa + H₂: n_H₂ = n_alcohol : 2 |
| 1 · làm quen | Cho 0,8 mol ethanol tác dụng với sodium dư. Tính thể tích khí H₂ thu được ở điều kiện chuẩn. | 9,916 L | 2ROH + 2Na → 2RONa + H₂: n_H₂ = n_alcohol : 2 |
| 2 · cơ bản | Cho 6 g propan-1-ol (C₃H₇OH) tác dụng với sodium dư. Tính thể tích khí H₂ thu được ở điều kiện chuẩn. (Cho C = 12; H = 1; O = 16.) | 1,2395 L | n_H₂ = (số nhóm OH) × n_alcohol : 2 |
| 2 · cơ bản | Cho 23 g ethanol (C₂H₅OH) tác dụng với sodium dư. Tính thể tích khí H₂ thu được ở điều kiện chuẩn. (Cho C = 12; H = 1; O = 16.) | 6,1975 L | n_H₂ = (số nhóm OH) × n_alcohol : 2 |
| 3 · nâng cao | Cho 27,9 g ethylene glycol (C₂H₄(OH)₂) tác dụng với sodium dư. Tính thể tích khí H₂ thu được ở điều kiện chuẩn. (Cho C = 12; H = 1; O = 16.) | 11,1555 L | n_H₂ = (số nhóm OH) × n_alcohol : 2 |
| 3 · nâng cao | Cho 9,2 g glycerol (C₃H₅(OH)₃) tác dụng với sodium dư. Tính thể tích khí H₂ thu được ở điều kiện chuẩn. (Cho C = 12; H = 1; O = 16.) | 3,7185 L | n_H₂ = (số nhóm OH) × n_alcohol : 2 |

## Lớp 12

### Thuỷ phân ester, xà phòng hoá chất béo

Mã `c12.ester_saponification` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Tính khối lượng chất theo phương trình hoá học · Nền Toán: Tỉ lệ thức

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Thuỷ phân hoàn toàn 17,6 g ethyl acetate (CH₃COOC₂H₅) bằng dung dịch NaOH vừa đủ. Tính khối lượng muối CH₃COONa thu được. (Cho C = 12; H = 1; O = 16; Na = 23.) | 16,4 g | RCOOR' + NaOH → RCOONa + R'OH: n_muối = n_ester |
| 1 · làm quen | Thuỷ phân hoàn toàn 25,9 g methyl acetate (CH₃COOCH₃) bằng dung dịch NaOH vừa đủ. Tính khối lượng muối CH₃COONa thu được. (Cho C = 12; H = 1; O = 16; Na = 23.) | 28,7 g | RCOOR' + NaOH → RCOONa + R'OH: n_muối = n_ester |
| 2 · cơ bản | Thuỷ phân hoàn toàn 14,8 g ethyl formate (HCOOC₂H₅) cần vừa đủ V mL dung dịch NaOH 2 M. Tính V. (Cho H = 1; C = 12; O = 16.) | 100 mL | n_NaOH = n_ester; V = n : C_M |
| 2 · cơ bản | Thuỷ phân hoàn toàn 39,6 g methyl propionate (C₂H₅COOCH₃) cần vừa đủ V mL dung dịch NaOH 2 M. Tính V. (Cho C = 12; H = 1; O = 16.) | 225 mL | n_NaOH = n_ester; V = n : C_M |
| 3 · nâng cao | Xà phòng hoá hoàn toàn 71,2 g tristearin ((C₁₇H₃₅COO)₃C₃H₅) bằng dung dịch NaOH vừa đủ. Tính khối lượng xà phòng (C₁₇H₃₅COONa) thu được. (Cho C = 12; H = 1; O = 16.) | 73,44 g | (RCOO)₃C₃H₅ + 3NaOH → 3RCOONa + C₃H₅(OH)₃: n_muối = 3·n_chất béo |
| 3 · nâng cao | Xà phòng hoá hoàn toàn 48,36 g tripalmitin ((C₁₅H₃₁COO)₃C₃H₅) bằng dung dịch NaOH vừa đủ. Tính khối lượng xà phòng (C₁₅H₃₁COONa) thu được. (Cho C = 12; H = 1; O = 16.) | 50,04 g | (RCOO)₃C₃H₅ + 3NaOH → 3RCOONa + C₃H₅(OH)₃: n_muối = 3·n_chất béo |

### Lên men glucose

Mã `c12.glucose_fermentation` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Hiệu suất phản ứng · Nền Toán: Tỉ số phần trăm. Tìm giá trị phần trăm của một số

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Lên men hoàn toàn 18 g glucose (C₆H₁₂O₆ → 2C₂H₅OH + 2CO₂). Tính khối lượng ethanol thu được. (Cho C = 12; H = 1; O = 16.) | 9,2 g | n_ethanol = 2·n_glucose; m = n · 46 |
| 1 · làm quen | Lên men hoàn toàn 72 g glucose (C₆H₁₂O₆ → 2C₂H₅OH + 2CO₂). Tính khối lượng ethanol thu được. (Cho C = 12; H = 1; O = 16.) | 36,8 g | n_ethanol = 2·n_glucose; m = n · 46 |
| 2 · cơ bản | Lên men 324 g glucose với hiệu suất 60% (C₆H₁₂O₆ → 2C₂H₅OH + 2CO₂). Tính thể tích khí CO₂ thu được ở điều kiện chuẩn. (Cho C = 12; H = 1; O = 16.) | 53,5464 L | n_CO₂ = 2·n_glucose × H : 100; V = n · 24,79 |
| 2 · cơ bản | Lên men 198 g glucose với hiệu suất 60% (C₆H₁₂O₆ → 2C₂H₅OH + 2CO₂). Tính thể tích khí CO₂ thu được ở điều kiện chuẩn. (Cho C = 12; H = 1; O = 16.) | 32,7228 L | n_CO₂ = 2·n_glucose × H : 100; V = n · 24,79 |
| 3 · nâng cao | Cần bao nhiêu gam glucose để lên men thu được 92 g ethanol, biết hiệu suất quá trình là 60%? (Cho C = 12; H = 1; O = 16.) | 300 g | m_glucose lí thuyết theo phương trình, rồi chia cho H |
| 3 · nâng cao | Cần bao nhiêu gam glucose để lên men thu được 64,4 g ethanol, biết hiệu suất quá trình là 90%? (Cho C = 12; H = 1; O = 16.) | 140 g | m_glucose lí thuyết theo phương trình, rồi chia cho H |

### Amine tác dụng với acid

Mã `c12.amine_salt` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Định luật bảo toàn khối lượng · Nền Toán: Tỉ lệ thức

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Cho 10,85 g methylamine (CH₃NH₂) tác dụng vừa đủ với dung dịch HCl. Tính khối lượng muối thu được. (Cho C = 12; H = 1; N = 14; Cl = 35,5.) | 23,625 g | RNH₂ + HCl → RNH₃Cl; m_muối = m_amine + m_HCl |
| 1 · làm quen | Cho 22,5 g ethylamine (C₂H₅NH₂) tác dụng vừa đủ với dung dịch HCl. Tính khối lượng muối thu được. (Cho C = 12; H = 1; N = 14; Cl = 35,5.) | 40,75 g | RNH₂ + HCl → RNH₃Cl; m_muối = m_amine + m_HCl |
| 2 · cơ bản | Cho 11,25 g ethylamine (C₂H₅NH₂) tác dụng vừa đủ với V mL dung dịch HCl 0,5 M. Tính V. (Cho C = 12; H = 1; N = 14.) | 500 mL | n_HCl = n_amine; V = n : C_M |
| 2 · cơ bản | Cho 1,55 g methylamine (CH₃NH₂) tác dụng vừa đủ với V mL dung dịch HCl 0,5 M. Tính V. (Cho C = 12; H = 1; N = 14.) | 100 mL | n_HCl = n_amine; V = n : C_M |
| 3 · nâng cao | Cho 46,5 g một amine đơn chức X tác dụng vừa đủ với HCl, thu được 64,75 g muối. Công thức của X là (cho H = 1; C = 12; N = 14; Cl = 35,5) A. C₆H₅NH₂  B. C₃H₇NH₂  C. C₂H₅NH₂  D. (CH₃)₂NH | C₆H₅NH₂ | Bảo toàn khối lượng: m_HCl = m_muối − m_amine; n_X = n_HCl; M_X = m : n |
| 3 · nâng cao | Cho 4,5 g một amine đơn chức X tác dụng vừa đủ với HCl, thu được 8,15 g muối. Công thức của X là (cho H = 1; C = 12; N = 14; Cl = 35,5) A. C₃H₇NH₂  B. C₆H₅NH₂  C. CH₃NH₂  D. C₂H₅NH₂ | C₂H₅NH₂ | Bảo toàn khối lượng: m_HCl = m_muối − m_amine; n_X = n_HCl; M_X = m : n |

### Hệ số polymer hoá

Mã `c12.polymer_degree` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Mol và khối lượng mol (n = m/M) · Nền Toán: Nhân, chia số thập phân

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Một mẫu polystyrene (PS) có phân tử khối trung bình là 384800. Tính hệ số polymer hoá của mẫu đó (monomer: C₆H₅CH=CH₂). (Cho C = 12; H = 1.) | 3700 | n = M_polymer : M_monomer |
| 1 · làm quen | Một mẫu polyethylene (PE) có phân tử khối trung bình là 22400. Tính hệ số polymer hoá của mẫu đó (monomer: CH₂=CH₂). (Cho C = 12; H = 1.) | 800 | n = M_polymer : M_monomer |
| 2 · cơ bản | Một mẫu polystyrene (PS) có hệ số polymer hoá là 5500. Tính khối lượng mol trung bình của mẫu (monomer: C₆H₅CH=CH₂). (Cho C = 12; H = 1.) | 572000 g/mol | M_polymer = n × M_monomer |
| 2 · cơ bản | Một mẫu polypropylene (PP) có hệ số polymer hoá là 4100. Tính khối lượng mol trung bình của mẫu (monomer: CH₂=CH–CH₃). (Cho C = 12; H = 1.) | 172200 g/mol | M_polymer = n × M_monomer |
| 3 · nâng cao | Từ 72 kg monomer C₆H₅CH=CH₂ sản xuất polystyrene (PS) với hiệu suất 80%. Tính khối lượng polymer thu được. | 57,6 kg | Khối lượng được bảo toàn: m_polymer = m_monomer × H : 100 |
| 3 · nâng cao | Từ 144 kg monomer CH₂=CHCl sản xuất poly(vinyl chloride) (PVC) với hiệu suất 75%. Tính khối lượng polymer thu được. | 108 kg | Khối lượng được bảo toàn: m_polymer = m_monomer × H : 100 |

### Sức điện động chuẩn của pin điện hoá

Mã `c12.cell_emf` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Cân bằng phản ứng oxi hoá – khử · Nền Toán: Phép tính với số nguyên

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Tính sức điện động chuẩn của pin điện hoá tạo bởi hai cặp oxi hoá – khử: E°(Al³⁺/Al) = −1,66 V; E°(Ag⁺/Ag) = 0,8 V. | 2,46 V | E°_pin = E°(cathode) − E°(anode), cathode là cặp có thế điện cực lớn hơn |
| 1 · làm quen | Tính sức điện động chuẩn của pin điện hoá tạo bởi hai cặp oxi hoá – khử: E°(Fe²⁺/Fe) = −0,44 V; E°(Sn²⁺/Sn) = −0,14 V. | 0,3 V | E°_pin = E°(cathode) − E°(anode), cathode là cặp có thế điện cực lớn hơn |
| 2 · cơ bản | Tính sức điện động chuẩn của pin điện hoá tạo bởi hai cặp oxi hoá – khử: E°(Mg²⁺/Mg) = −2,37 V; E°(Al³⁺/Al) = −1,66 V. | 0,71 V | E°_pin = E°(cathode) − E°(anode), cathode là cặp có thế điện cực lớn hơn |
| 2 · cơ bản | Tính sức điện động chuẩn của pin điện hoá tạo bởi hai cặp oxi hoá – khử: E°(Sn²⁺/Sn) = −0,14 V; E°(Cu²⁺/Cu) = 0,34 V. | 0,48 V | E°_pin = E°(cathode) − E°(anode), cathode là cặp có thế điện cực lớn hơn |
| 3 · nâng cao | Pin điện hoá Zn–Sn có sức điện động chuẩn 0,62 V. Biết E°(Sn²⁺/Sn) = −0,14 V và Sn là cực dương. Tính thế điện cực chuẩn E°(Zn²⁺/Zn). | -0,76 V | E°(anode) = E°(cathode) − E°_pin |
| 3 · nâng cao | Pin điện hoá Ni–Ag có sức điện động chuẩn 1,06 V. Biết E°(Ag⁺/Ag) = 0,8 V và Ag là cực dương. Tính thế điện cực chuẩn E°(Ni²⁺/Ni). | -0,26 V | E°(anode) = E°(cathode) − E°_pin |

### Điện phân (định luật Faraday)

Mã `c12.electrolysis` · Học kì 2 · Vững sau ít nhất 10 câu · Cần trước: Sức điện động chuẩn của pin điện hoá, Mol và khối lượng mol (n = m/M) · Nền Toán: Tỉ lệ thức

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Điện phân dung dịch ZnSO₄ với điện cực trơ, cường độ dòng điện 2 A trong 9650 giây. Tính khối lượng Zn bám vào cathode. (Cho Zn = 65; F = 96 500 C/mol.) | 6,5 g | m = A·I·t : (n·F) |
| 1 · làm quen | Điện phân dung dịch ZnSO₄ với điện cực trơ, cường độ dòng điện 2,5 A trong 965 giây. Tính khối lượng Zn bám vào cathode. (Cho Zn = 65; F = 96 500 C/mol.) | 0,8125 g | m = A·I·t : (n·F) |
| 2 · cơ bản | Điện phân dung dịch NiSO₄ với điện cực trơ, cường độ dòng điện 2,5 A trong 90 phút. Tính khối lượng Ni bám vào cathode. (Cho Ni = 59; F = 96 500 C/mol.) (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 4,13 g | Đổi phút sang giây; m = A·I·t : (n·F) |
| 2 · cơ bản | Điện phân dung dịch CuSO₄ với điện cực trơ, cường độ dòng điện 5 A trong 20 phút. Tính khối lượng Cu bám vào cathode. (Cho Cu = 64; F = 96 500 C/mol.) (Làm tròn kết quả đến hai chữ số sau dấu phẩy.) | 1,99 g | Đổi phút sang giây; m = A·I·t : (n·F) |
| 3 · nâng cao | Điện phân dung dịch ZnSO₄ với điện cực trơ, cường độ dòng điện 2 A. Sau bao lâu thì thu được 5,2 g Zn ở cathode? (Cho Zn = 65; F = 96 500 C/mol.) | 7720 s | t = m·n·F : (A·I) |
| 3 · nâng cao | Điện phân dung dịch NiSO₄ với điện cực trơ, cường độ dòng điện 4 A. Sau bao lâu thì thu được 5,9 g Ni ở cathode? (Cho Ni = 59; F = 96 500 C/mol.) | 4825 s | t = m·n·F : (A·I) |
