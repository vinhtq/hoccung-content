# Học cùng · Ngữ văn: kỹ năng và câu hỏi mẫu để thầy cô xem lại

Tạo tự động ngày 20/12/2026 từ mã nguồn (hoccung-backend, `review_export`). 20 kỹ năng, lớp 2–12, 2 câu mẫu cho mỗi độ khó. Đừng sửa file này trực tiếp: góp ý vào file CSV đi kèm.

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

Ghi nhận xét vào file **literature.csv** (cột «Nhận xét: Đạt / Sửa / Bỏ» và «Góp ý»), mở bằng Excel hoặc Google Sheets.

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
- **Nguồn câu hỏi (Ngữ văn):** khi học sinh làm bài, không có câu nào do AI viết ra. Câu hỏi được ghép từ
  các danh sách soạn sẵn trong `hoccung-content/literature/` (từ ngữ, câu ví dụ, thành ngữ, tục ngữ, yếu tố
  Hán Việt, văn bản đọc hiểu, câu hỏi đọc hiểu). Các danh sách này là **bản nháp đầu, soạn với sự hỗ trợ của
  AI**, chưa được giáo viên duyệt. Một mục sai sẽ làm sai nhiều câu: xin thầy cô xem cả các file danh sách,
  không chỉ câu mẫu dưới đây. Thể thơ được tính từ số dòng và số chữ mỗi dòng.
- **Chấm:** câu trắc nghiệm có 4 phương án (một số câu 2–3 phương án), thứ tự phương án được xáo. Câu tự viết
  (ví dụ viết từ trái nghĩa) chấp nhận mọi đáp án trong danh sách, không phân biệt chữ hoa, dấu câu; viết đúng
  từ nhưng sai dấu thanh được nửa điểm và được nhắc chính tả.
- **Luyện viết (viết đoạn, viết bài):** học sinh tự viết theo đề ở cuối file này; AI nhận xét theo 4 điểm của
  bảng kiểm (ý, bố cục, dẫn chứng, diễn đạt) với ba mức Đạt / Gần đạt / Chưa đạt, kèm câu hỏi gợi ý và tối đa
  5 lỗi chính tả. AI được dặn không viết hộ, không đưa đoạn mẫu; nhận xét không phải điểm số và không tính vào
  mức độ nắm vững kỹ năng. Xin thầy cô xem đề, khoảng số chữ và câu hỏi của từng bảng kiểm.

## Văn bản đọc hiểu

### Bánh trôi nước · Hồ Xuân Hương

Mã `banh_troi_nuoc` · Nguồn: văn bản gốc, **cần đối chiếu với SGK / bản in chuẩn**

> Thân em vừa trắng lại vừa tròn,  
> Bảy nổi ba chìm với nước non.  
> Rắn nát mặc dầu tay kẻ nặn,  
> Mà em vẫn giữ tấm lòng son.  

### Qua Đèo Ngang · Bà Huyện Thanh Quan

Mã `qua_deo_ngang` · Nguồn: văn bản gốc, **cần đối chiếu với SGK / bản in chuẩn**

> Bước tới Đèo Ngang, bóng xế tà,  
> Cỏ cây chen đá, lá chen hoa.  
> Lom khom dưới núi, tiều vài chú,  
> Lác đác bên sông, chợ mấy nhà.  
> Nhớ nước đau lòng, con quốc quốc,  
> Thương nhà mỏi miệng, cái gia gia.  
> Dừng chân đứng lại, trời, non, nước,  
> Một mảnh tình riêng, ta với ta.  

### Bạn đến chơi nhà · Nguyễn Khuyến

Mã `ban_den_choi_nha` · Nguồn: văn bản gốc, **cần đối chiếu với SGK / bản in chuẩn**

> Đã bấy lâu nay, bác tới nhà,  
> Trẻ thời đi vắng, chợ thời xa.  
> Ao sâu nước cả, khôn chài cá,  
> Vườn rộng rào thưa, khó đuổi gà.  
> Cải chửa ra cây, cà mới nụ,  
> Bầu vừa rụng rốn, mướp đương hoa.  
> Đầu trò tiếp khách, trầu không có,  
> Bác đến chơi đây, ta với ta.  

### Thu điếu (Câu cá mùa thu) · Nguyễn Khuyến

Mã `thu_dieu` · Nguồn: văn bản gốc, **cần đối chiếu với SGK / bản in chuẩn**

> Ao thu lạnh lẽo nước trong veo,  
> Một chiếc thuyền câu bé tẻo teo.  
> Sóng biếc theo làn hơi gợn tí,  
> Lá vàng trước gió khẽ đưa vèo.  
> Tầng mây lơ lửng trời xanh ngắt,  
> Ngõ trúc quanh co khách vắng teo.  
> Tựa gối, ôm cần lâu chẳng được,  
> Cá đâu đớp động dưới chân bèo.  

### Công cha như núi Thái Sơn · Ca dao

Mã `cong_cha` · Nguồn: văn học dân gian

> Công cha như núi Thái Sơn,  
> Nghĩa mẹ như nước trong nguồn chảy ra.  
> Một lòng thờ mẹ kính cha,  
> Cho tròn chữ hiếu mới là đạo con.  

### Trong đầm gì đẹp bằng sen · Ca dao

Mã `trong_dam` · Nguồn: văn học dân gian

> Trong đầm gì đẹp bằng sen,  
> Lá xanh bông trắng lại chen nhị vàng.  
> Nhị vàng bông trắng lá xanh,  
> Gần bùn mà chẳng hôi tanh mùi bùn.  

### Mưa đầu mùa · Học cùng biên soạn

Mã `mua_dau_mua` · Nguồn: Học cùng biên soạn

> Mây đen kéo về rồi,  
> Gió lùa qua ngõ nhỏ.  
> Lộp độp trên mái lá,  
> Mưa rơi xuống vườn xưa.  
> Cây cau ngẩng đầu đón,  
> Chị chuối vẫy tay chào.  
> Đất nằm im lặng thở,  
> Thơm mùi cỏ non tơ.  

### Buổi sáng · Học cùng biên soạn

Mã `buoi_sang` · Nguồn: Học cùng biên soạn

> Ông mặt trời thức dậy,  
> Đánh thức cả xóm làng.  
> Chim chuyền cành ríu rít,  
> Lúa trải thảm vàng sang.  

### Cây bút chì · Học cùng biên soạn

Mã `but_chi` · Nguồn: Học cùng biên soạn

> Năm lớp sáu, tôi có một cây bút chì màu xanh mà bố mua cho trong ngày khai giảng. Tôi quý nó lắm, chỉ dùng để vẽ những bức tranh đẹp nhất.  
>
> Một hôm, Minh, bạn ngồi cạnh tôi, quên mang bút trong giờ kiểm tra. Minh lúng túng lục cặp, mặt đỏ bừng. Tôi nhìn cây bút chì xanh, rồi lại nhìn Minh. Cuối cùng, tôi bẻ đôi cây bút, chuốt lại một nửa và đưa cho bạn.  
>
> Hôm ấy về nhà, tôi kể lại cho bố nghe, lòng vẫn còn tiếc. Bố xoa đầu tôi và nói: "Cây bút ngắn đi một nửa, nhưng con thì vừa lớn thêm một chút đấy."  
>
> Đến bây giờ, nửa cây bút chì ấy vẫn nằm trong hộp bút của tôi. Mỗi lần nhìn thấy nó, tôi lại nhớ đến lời bố.  

### Ông lão trồng cây · Học cùng biên soạn

Mã `ong_lao_trong_cay` · Nguồn: Học cùng biên soạn

> Đầu làng có một ông lão đã ngoài tám mươi tuổi. Sáng nào ông cũng chống gậy ra bãi đất trống, cặm cụi đào hố, trồng những cây mít non.  
>
> Một cậu bé đi ngang qua, tò mò hỏi: "Ông ơi, cây mít phải mười năm nữa mới có quả. Lúc ấy ông còn ăn được không ạ?"  
>
> Ông lão cười hiền: "Cây mít ông đang ăn hôm nay là do ông nội ông trồng. Ông trồng cây này cho các cháu, cũng như ông nội ông đã trồng cho ông."  
>
> Cậu bé đứng lặng hồi lâu. Chiều hôm ấy, cậu xách xô nước ra tưới cho những cây mít non cùng ông.  

### Đọc sách mỗi ngày · Học cùng biên soạn

Mã `doc_sach` · Nguồn: Học cùng biên soạn

> Trong thời đại mà điện thoại có thể trả lời mọi câu hỏi chỉ trong vài giây, nhiều người cho rằng đọc sách không còn cần thiết. Thật ra, đọc sách mỗi ngày vẫn là một thói quen quý giá đối với mỗi người, nhất là với tuổi trẻ.  
>
> Trước hết, sách mở rộng hiểu biết của chúng ta. Một cuốn sách lịch sử đưa ta trở về hàng nghìn năm trước; một cuốn sách khoa học giúp ta hiểu vì sao cầu vồng xuất hiện sau cơn mưa. Những điều ấy không chỉ là thông tin rời rạc mà được sắp xếp mạch lạc, giúp ta hiểu sâu và nhớ lâu.  
>
> Không chỉ vậy, đọc sách còn rèn luyện khả năng tập trung. Khác với việc lướt qua những đoạn video ngắn, đọc một cuốn sách đòi hỏi ta theo dõi một mạch suy nghĩ dài. Nhiều nghiên cứu cho thấy người có thói quen đọc sách thường ghi nhớ tốt hơn và diễn đạt mạch lạc hơn.  
>
> Tuy nhiên, đọc sách không có nghĩa là đọc thật nhiều mà không chọn lọc. Mỗi ngày chỉ cần hai mươi phút với một cuốn sách hay, đọc chậm và suy ngẫm, cũng đủ để mỗi người lớn lên từng chút một.  

### Hãy tiết kiệm nước · Học cùng biên soạn

Mã `tiet_kiem_nuoc` · Nguồn: Học cùng biên soạn

> Nhiều người nghĩ rằng nước là thứ vô tận, mở vòi ra là có. Nhưng sự thật không như vậy: nước ngọt mà con người có thể sử dụng chỉ chiếm một phần rất nhỏ trong tổng lượng nước trên Trái Đất. Vì thế, tiết kiệm nước là trách nhiệm của mỗi chúng ta.  
>
> Tiết kiệm nước trước hết là để bảo vệ nguồn sống chung. Ở nhiều vùng, người dân phải đi bộ hàng giờ mới lấy được một can nước sạch. Mỗi lít nước ta lãng phí là một lít nước người khác có thể đang thiếu.  
>
> Hơn nữa, tiết kiệm nước không hề khó. Khoá vòi khi đánh răng, sửa ngay vòi nước bị rỉ, dùng nước vo gạo để tưới cây: những việc nhỏ ấy, nếu ai cũng làm, sẽ giữ lại được một lượng nước rất lớn.  
>
> Có người cho rằng một gia đình tiết kiệm thì chẳng thay đổi được gì. Nhưng biển lớn cũng được làm nên từ những giọt nước nhỏ. Hãy bắt đầu từ chính mình, ngay hôm nay.  

### Rừng ngập mặn · Học cùng biên soạn

Mã `rung_ngap_man` · Nguồn: Học cùng biên soạn

> Rừng ngập mặn là kiểu rừng mọc ở vùng đất ven biển, nơi nước mặn và nước ngọt gặp nhau và thuỷ triều lên xuống mỗi ngày. Ở Việt Nam, rừng ngập mặn có nhiều ở Cà Mau, Cần Giờ (Thành phố Hồ Chí Minh) và ven biển các tỉnh phía Bắc.  
>
> Các loài cây ngập mặn như đước, mắm, bần có những đặc điểm riêng để sống được trong môi trường khắc nghiệt. Cây đước có rễ chống mọc từ thân xuống bùn, giúp cây đứng vững trước sóng. Cây mắm có rễ thở nhô lên khỏi mặt bùn để lấy không khí.  
>
> Rừng ngập mặn mang lại nhiều lợi ích. Thứ nhất, rừng như một bức tường xanh chắn sóng, giảm sức tàn phá của bão và chống xói lở bờ biển. Thứ hai, đây là nơi sinh sống và sinh sản của nhiều loài tôm, cua, cá và chim. Thứ ba, rừng giữ lại phù sa, giúp bồi đắp đất mới ra phía biển.  
>
> Tuy vậy, diện tích rừng ngập mặn đang bị thu hẹp do việc phá rừng để nuôi tôm và xây dựng. Bảo vệ và trồng lại rừng ngập mặn là cách để bảo vệ chính cuộc sống của người dân ven biển.  

### Loài ong mật · Học cùng biên soạn

Mã `ong_mat` · Nguồn: Học cùng biên soạn

> Ong mật sống thành đàn, mỗi đàn có thể lên tới hàng chục nghìn con. Trong một đàn thường có ba loại ong: ong chúa, ong thợ và ong đực.  
>
> Ong chúa là con ong duy nhất đẻ trứng trong đàn. Ong thợ chiếm số lượng đông nhất; chúng làm hầu hết mọi việc như xây tổ, nuôi ấu trùng, bảo vệ tổ và đi lấy mật hoa. Ong đực có nhiệm vụ giao phối với ong chúa.  
>
> Khi tìm thấy một vườn hoa nhiều mật, ong thợ bay về tổ và thực hiện một "điệu nhảy" đặc biệt. Qua hướng và tốc độ của điệu nhảy, những con ong khác biết được vườn hoa ở hướng nào và cách tổ bao xa.  
>
> Ong mật không chỉ làm ra mật mà còn giúp thụ phấn cho cây trồng. Nhờ ong, nhiều loại cây ăn quả cho năng suất cao hơn.  

### Cánh đồng buổi sớm · Học cùng biên soạn

Mã `canh_dong` · Nguồn: Học cùng biên soạn

> Mặt trời vừa nhô lên sau lũy tre làng, rải những tia nắng vàng nhạt xuống cánh đồng. Lúa đang thì con gái, xanh mướt một màu, lá lúa còn đọng những giọt sương long lanh như hạt ngọc. Gió nhẹ thổi qua, cả cánh đồng gợn lên như sóng. Xa xa, mấy cánh cò trắng chấp chới bay, thong thả đáp xuống bờ ruộng.  

### Gửi bà · Học cùng biên soạn

Mã `thu_gui_ba` · Nguồn: Học cùng biên soạn

> Bà ơi, đã ba tháng cháu chưa được về quê. Cháu nhớ bà nhiều lắm! Cháu nhớ những buổi trưa hè nằm trên chiếc võng tre, nghe bà kể chuyện cổ tích. Cháu nhớ cả mùi nồi cơm bà nấu bằng rơm, thơm đến lạ. Ở thành phố, chẳng có ai quạt cho cháu ngủ như bà. Cháu mong mau đến hè để được chạy ào vào lòng bà.  

## Lớp 2

### Chính tả (ch/tr, s/x, r/d/gi, l/n, dấu hỏi/dấu ngã)

Mã `v2.spelling` · Học kì 1 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ nào viết đúng chính tả? A. chung thực  B. trung thực | trung thực | Viết đúng: «trung thực» (ch/tr). |
| 1 · làm quen | Từ nào viết đúng chính tả? A. nghĩ ngơi  B. nghỉ ngơi | nghỉ ngơi | Viết đúng: «nghỉ ngơi» (dấu hỏi/dấu ngã). |
| 2 · cơ bản | Chọn từ viết đúng chính tả. A. mõi mệt  B. dũng cảm  C. dủng cảm  D. nghĩ ngơi | dũng cảm | Viết đúng: «dũng cảm» (dấu hỏi/dấu ngã). |
| 2 · cơ bản | Chọn từ viết đúng chính tả. A. rịu ràng  B. rực rỡ  C. dản dị  D. dộn dàng | rực rỡ | Viết đúng: «rực rỡ» (r/d/gi). |
| 3 · nâng cao | Từ nào viết SAI chính tả? A. nặng nề  B. nong nanh  C. lo lắng  D. lung linh | nong nanh | «nong nanh» viết sai, phải viết là «long lanh» (l/n). |
| 3 · nâng cao | Từ nào viết SAI chính tả? A. trung thực  B. trầm trồ  C. chong veo  D. che chở | chong veo | «chong veo» viết sai, phải viết là «trong veo» (ch/tr). |

### Từ chỉ sự vật, hoạt động, đặc điểm

Mã `v2.word_types` · Học kì 1 · Vững sau ít nhất 5 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ «cái bút» là từ chỉ gì? A. sự vật  B. hoạt động  C. đặc điểm | sự vật | «cái bút» là từ chỉ sự vật. |
| 1 · làm quen | Từ «nhảy» là từ chỉ gì? A. hoạt động  B. sự vật  C. đặc điểm | hoạt động | «nhảy» là từ chỉ hoạt động. |
| 2 · cơ bản | Từ nào là từ chỉ sự vật? A. chạy  B. bơi  C. ngọt  D. bông hoa | bông hoa | «bông hoa» là từ chỉ sự vật. |
| 2 · cơ bản | Từ nào là từ chỉ sự vật? A. hát  B. chạy  C. ghế  D. nhanh | ghế | «ghế» là từ chỉ sự vật. |
| 3 · nâng cao | Dòng nào gồm toàn từ chỉ sự vật? A. nhảy, bông hoa, cái bút  B. ghế, mặt trời, dũng cảm  C. mẹ, bông hoa, quyển vở  D. cái bút, ghế, to | mẹ, bông hoa, quyển vở | Các từ mẹ, bông hoa, quyển vở đều là từ chỉ sự vật; mỗi dòng còn lại có một từ thuộc loại khác. |
| 3 · nâng cao | Dòng nào gồm toàn từ chỉ sự vật? A. bông hoa, mặt trời, nhanh  B. học sinh, ghế, viết  C. nhảy, dòng sông, học sinh  D. cây, ghế, quyển vở | cây, ghế, quyển vở | Các từ cây, ghế, quyển vở đều là từ chỉ sự vật; mỗi dòng còn lại có một từ thuộc loại khác. |

## Lớp 4

### Câu kể, câu hỏi, câu cảm, câu khiến

Mã `v4.sentence_purpose` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Từ chỉ sự vật, hoạt động, đặc điểm

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Câu «Mẹ em là giáo viên.» thuộc kiểu câu nào? A. câu kể  B. câu cảm  C. câu hỏi  D. câu khiến | câu kể | Câu dùng để kể, tả hoặc giới thiệu về sự vật, sự việc là câu kể. |
| 1 · làm quen | Câu «Bạn có thích đọc truyện không?» thuộc kiểu câu nào? A. câu hỏi  B. câu kể  C. câu cảm  D. câu khiến | câu hỏi | Câu dùng để hỏi về điều mình chưa biết là câu hỏi. |
| 2 · cơ bản | Câu nào là câu khiến? A. Con đi rửa tay rồi ăn cơm nhé.  B. Thương quá, chú chim bị ướt hết rồi!  C. Bạn có thích đọc truyện không?  D. Mùa thu, lá vàng rơi đầy ngõ. | Con đi rửa tay rồi ăn cơm nhé. | «Con đi rửa tay rồi ăn cơm nhé.» dùng để nêu yêu cầu, đề nghị, mong muốn. |
| 2 · cơ bản | Câu nào là câu cảm? A. Sáng nay, em đi học sớm.  B. Ôi, bông hoa đẹp quá!  C. Ai là người vẽ bức tranh này?  D. Con đi rửa tay rồi ăn cơm nhé. | Ôi, bông hoa đẹp quá! | «Ôi, bông hoa đẹp quá!» dùng để bộc lộ cảm xúc của người nói. |
| 3 · nâng cao | Câu «Thương quá, chú chim bị ướt hết rồi!» dùng để làm gì? A. Bộc lộ cảm xúc của người nói  B. Hỏi về điều mình chưa biết  C. Kể, tả hoặc giới thiệu về sự vật, sự việc  D. Nêu yêu cầu, đề nghị, mong muốn | Bộc lộ cảm xúc của người nói | Đây là câu cảm: câu dùng để bộc lộ cảm xúc của người nói. |
| 3 · nâng cao | Câu «Ôi chao, chiếc bánh thơm làm sao!» dùng để làm gì? A. Bộc lộ cảm xúc của người nói  B. Hỏi về điều mình chưa biết  C. Nêu yêu cầu, đề nghị, mong muốn  D. Kể, tả hoặc giới thiệu về sự vật, sự việc | Bộc lộ cảm xúc của người nói | Đây là câu cảm: câu dùng để bộc lộ cảm xúc của người nói. |

### Dấu câu (dấu chấm, phẩy, hỏi, chấm than, hai chấm)

Mã `v4.punctuation` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Câu kể, câu hỏi, câu cảm, câu khiến

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Chọn dấu câu thích hợp điền vào chỗ trống: «Ông em thường đọc báo sau bữa sáng……» A. Dấu chấm hỏi (?)  B. Dấu phẩy (,)  C. Dấu hai chấm (:)  D. Dấu chấm (.) | Dấu chấm (.) | Điền dấu chấm (.). |
| 1 · làm quen | Chọn dấu câu thích hợp điền vào chỗ trống: «Bao giờ lớp mình đi tham quan……» A. Dấu chấm hỏi (?)  B. Dấu chấm than (!)  C. Dấu hai chấm (:)  D. Dấu phẩy (,) | Dấu chấm hỏi (?) | Điền dấu chấm hỏi (?). |
| 2 · cơ bản | Chọn dấu câu thích hợp điền vào chỗ trống: «Bạn tên là gì……» A. Dấu chấm (.)  B. Dấu chấm than (!)  C. Dấu chấm hỏi (?)  D. Dấu hai chấm (:) | Dấu chấm hỏi (?) | Điền dấu chấm hỏi (?). |
| 2 · cơ bản | Chọn dấu câu thích hợp điền vào chỗ trống: «Mùa xuân…… cây cối đâm chồi nảy lộc.» A. Dấu phẩy (,)  B. Dấu hai chấm (:)  C. Dấu chấm hỏi (?)  D. Dấu chấm (.) | Dấu phẩy (,) | Điền dấu phẩy (,). |
| 3 · nâng cao | Chọn dấu câu thích hợp điền vào chỗ trống: «Lan hỏi Nam…… "Cậu đã đọc cuốn truyện này chưa?"» A. Dấu phẩy (,)  B. Dấu hai chấm (:)  C. Dấu chấm (.)  D. Dấu chấm hỏi (?) | Dấu hai chấm (:) | Điền dấu hai chấm (:). |
| 3 · nâng cao | Chọn dấu câu thích hợp điền vào chỗ trống: «Lan hỏi Nam…… "Cậu đã đọc cuốn truyện này chưa?"» A. Dấu phẩy (,)  B. Dấu chấm hỏi (?)  C. Dấu chấm (.)  D. Dấu hai chấm (:) | Dấu hai chấm (:) | Điền dấu hai chấm (:). |

## Lớp 5

### Từ đồng nghĩa

Mã `v5.synonyms` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Từ chỉ sự vật, hoạt động, đặc điểm

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ nào đồng nghĩa với «lớn»? A. cần cù  B. to  C. mất  D. vui mừng | to | Nhóm từ đồng nghĩa: to, lớn, to lớn. |
| 1 · làm quen | Từ nào đồng nghĩa với «tí hon»? A. to lớn  B. thông minh  C. bé  D. ăn | bé | Nhóm từ đồng nghĩa: nhỏ, bé, tí hon. |
| 2 · cơ bản | Từ nào không cùng nhóm nghĩa với các từ còn lại: xinh, đẹp, xinh đẹp, non sông? A. non sông  B. xinh  C. xinh đẹp  D. đẹp | non sông | đẹp, xinh đẹp, xinh là các từ đồng nghĩa; «non sông» thuộc nhóm nghĩa khác. |
| 2 · cơ bản | Từ nào không cùng nhóm nghĩa với các từ còn lại: đất nước, non sông, mau, Tổ quốc? A. non sông  B. mau  C. Tổ quốc  D. đất nước | mau | non sông, đất nước, Tổ quốc là các từ đồng nghĩa; «mau» thuộc nhóm nghĩa khác. |
| 3 · nâng cao | Dòng nào gồm các từ đồng nghĩa? A. hi sinh, xinh, đẹp  B. lớn, to, to lớn  C. lẹ, anh dũng, gan dạ  D. bé, chết, qua đời | lớn, to, to lớn | lớn, to, to lớn là các từ đồng nghĩa. |
| 3 · nâng cao | Dòng nào gồm các từ đồng nghĩa? A. vui mừng, xinh, vui vẻ  B. mất, hiền hậu, hiền lành  C. sáng dạ, thông minh, nhanh trí  D. nhỏ, Tổ quốc, giang sơn | sáng dạ, thông minh, nhanh trí | sáng dạ, thông minh, nhanh trí là các từ đồng nghĩa. |

### Từ trái nghĩa

Mã `v5.antonyms` · Học kì 1 · Vững sau ít nhất 6 câu · Cần trước: Từ chỉ sự vật, hoạt động, đặc điểm

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ trái nghĩa với «đông» là A. vắng  B. giàu  C. lười nhác  D. thật thà | vắng | Từ trái nghĩa với «đông»: vắng. |
| 1 · làm quen | Từ trái nghĩa với «cao» là A. chăm chỉ  B. thấp  C. sạch  D. xấu | thấp | Từ trái nghĩa với «cao»: thấp. |
| 2 · cơ bản | Viết một từ trái nghĩa với «khó». | dễ | Từ trái nghĩa với «khó»: dễ. |
| 2 · cơ bản | Viết một từ trái nghĩa với «cao». | thấp | Từ trái nghĩa với «cao»: thấp. |
| 3 · nâng cao | Cặp từ nào là cặp từ trái nghĩa? A. qua đời – hi sinh  B. đẹp – xinh đẹp  C. nhanh – chậm  D. nhanh trí – thông minh | nhanh – chậm | «nhanh» và «chậm» có nghĩa trái ngược nhau; các cặp còn lại là từ đồng nghĩa. |
| 3 · nâng cao | Cặp từ nào là cặp từ trái nghĩa? A. mất – qua đời  B. xơi – ăn  C. sạch – bẩn  D. thông minh – nhanh trí | sạch – bẩn | «sạch» và «bẩn» có nghĩa trái ngược nhau; các cặp còn lại là từ đồng nghĩa. |

## Lớp 6

### Từ đơn, từ ghép, từ láy

Mã `v6.word_structure` · Học kì 1 · Vững sau ít nhất 8 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Từ «ăn» thuộc loại từ nào? A. Từ đơn  B. Từ ghép  C. Từ láy | Từ đơn | «ăn» là từ đơn. |
| 1 · làm quen | Từ «máy bay» thuộc loại từ nào? A. Từ ghép  B. Từ đơn  C. Từ láy | Từ ghép | «máy bay» là từ ghép. |
| 2 · cơ bản | Từ nào là từ ghép? A. thăm thẳm  B. gió  C. sông  D. núi sông | núi sông | «núi sông» là từ ghép. |
| 2 · cơ bản | Từ nào là từ láy? A. quần áo  B. máy bay  C. lác đác  D. sông | lác đác | «lác đác» là từ láy. |
| 3 · nâng cao | Từ nào KHÔNG phải là từ láy? A. lom khom  B. xinh xắn  C. tươi tốt  D. lác đác | tươi tốt | «tươi tốt» là từ ghép: các tiếng đều có nghĩa, chúng chỉ giống nhau một phần về âm. |
| 3 · nâng cao | Từ nào KHÔNG phải là từ láy? A. lom khom  B. tốt tươi  C. mênh mông  D. xinh xắn | tốt tươi | «tốt tươi» là từ ghép: các tiếng đều có nghĩa, chúng chỉ giống nhau một phần về âm. |

### Biện pháp tu từ so sánh, nhân hoá, ẩn dụ

Mã `v6.rhetoric_basic` · Học kì 1 · Vững sau ít nhất 8 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Câu «Gần mực thì đen, gần đèn thì rạng.» sử dụng biện pháp tu từ nào? A. So sánh  B. Nói giảm nói tránh  C. Ẩn dụ  D. Nhân hoá | Ẩn dụ | Biện pháp ẩn dụ. |
| 1 · làm quen | Câu «Cây bàng đứng trầm ngâm bên góc sân trường.» sử dụng biện pháp tu từ nào? A. So sánh  B. Hoán dụ  C. Nhân hoá  D. Nói quá | Nhân hoá | Biện pháp nhân hoá. |
| 2 · cơ bản | Câu nào sử dụng biện pháp tu từ so sánh? A. Hai mắt chú mèo tròn như hai hòn bi ve.  B. Cô ấy đẹp nghiêng nước nghiêng thành.  C. Có bàn tay chăm chỉ, đất cằn cũng nở hoa.  D. Bài viết của em còn chưa được hay lắm. | Hai mắt chú mèo tròn như hai hòn bi ve. | «Hai mắt chú mèo tròn như hai hòn bi ve.» dùng biện pháp so sánh. |
| 2 · cơ bản | Câu nào sử dụng biện pháp tu từ nhân hoá? A. Bài toán này khó đến mức nghĩ nát óc cũng không ra.  B. Bài viết của em còn chưa được hay lắm.  C. Mỗi sáng mẹ dậy sớm, mỗi trưa mẹ tất bật, mỗi tối mẹ lại thức khuya.  D. Bác chim sẻ gọi cả xóm thức dậy. | Bác chim sẻ gọi cả xóm thức dậy. | «Bác chim sẻ gọi cả xóm thức dậy.» dùng biện pháp nhân hoá. |
| 3 · nâng cao | Câu «Hai mắt chú mèo tròn như hai hòn bi ve.» sử dụng biện pháp tu từ nào? A. Điệp ngữ  B. Nhân hoá  C. Nói giảm nói tránh  D. So sánh | So sánh | Biện pháp so sánh. |
| 3 · nâng cao | Câu «Lòng mẹ bao la như biển cả.» sử dụng biện pháp tu từ nào? A. Nói giảm nói tránh  B. So sánh  C. Nhân hoá  D. Nói quá | So sánh | Biện pháp so sánh. |

### Thành ngữ

Mã `v6.idioms` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Từ đồng nghĩa

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Thành ngữ «Ăn cháo đá bát» có nghĩa là gì? A. Chi tiêu dè sẻn, tiết kiệm trong lúc khó khăn  B. Hiểu biết hạn hẹp mà lại tự cho là giỏi  C. Vô ơn, phụ bạc người đã giúp đỡ mình  D. Làm được những việc vô cùng lớn lao | Vô ơn, phụ bạc người đã giúp đỡ mình | «Ăn cháo đá bát»: vô ơn, phụ bạc người đã giúp đỡ mình. |
| 1 · làm quen | Thành ngữ «Một nắng hai sương» có nghĩa là gì? A. Sinh nở bình an, mẹ và con đều khoẻ mạnh  B. Vô ơn, phụ bạc người đã giúp đỡ mình  C. Cùng nhau chia sẻ lúc sung sướng cũng như lúc khó khăn  D. Làm lụng vất vả từ sáng sớm đến tối | Làm lụng vất vả từ sáng sớm đến tối | «Một nắng hai sương»: làm lụng vất vả từ sáng sớm đến tối. |
| 2 · cơ bản | Thành ngữ nào có nghĩa: «vượt qua mọi gian khổ, khó khăn (lời chúc khi lên đường)»? A. Chân cứng đá mềm  B. Ăn cháo đá bát  C. Cưỡi ngựa xem hoa  D. Thắt lưng buộc bụng | Chân cứng đá mềm | «Chân cứng đá mềm»: vượt qua mọi gian khổ, khó khăn (lời chúc khi lên đường). |
| 2 · cơ bản | Thành ngữ nào có nghĩa: «hiểu biết hạn hẹp mà lại tự cho là giỏi»? A. Ăn cháo đá bát  B. Ếch ngồi đáy giếng  C. Một nắng hai sương  D. Thắt lưng buộc bụng | Ếch ngồi đáy giếng | «Ếch ngồi đáy giếng»: hiểu biết hạn hẹp mà lại tự cho là giỏi. |
| 3 · nâng cao | Chọn thành ngữ thích hợp điền vào chỗ trống: «Chúc các anh lên đường ……, sớm trở về.» A. Đẽo cày giữa đường  B. Chân cứng đá mềm  C. Đồng cam cộng khổ  D. Cưỡi ngựa xem hoa | Chân cứng đá mềm | «Chân cứng đá mềm»: vượt qua mọi gian khổ, khó khăn (lời chúc khi lên đường). |
| 3 · nâng cao | Chọn thành ngữ thích hợp điền vào chỗ trống: «Hai người bạn ấy đã …… suốt những năm tháng gian khó.» A. Đồng cam cộng khổ  B. Mẹ tròn con vuông  C. Thắt lưng buộc bụng  D. Dời non lấp biển | Đồng cam cộng khổ | «Đồng cam cộng khổ»: cùng nhau chia sẻ lúc sung sướng cũng như lúc khó khăn. |

### Đọc hiểu truyện (ngôi kể, nhân vật, chi tiết, ý nghĩa)

Mã `v6.narrative_reading` · Học kì 1 · Vững sau ít nhất 8 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | [Văn bản: Cây bút chì] Cây bút chì của nhân vật "tôi" có màu gì? A. Màu đen  B. Màu đỏ  C. Màu vàng  D. Màu xanh | Màu xanh | "Tôi có một cây bút chì màu xanh mà bố mua cho trong ngày khai giảng." |
| 1 · làm quen | [Văn bản: Ông lão trồng cây] Ông lão trồng loại cây gì? A. Cây tre  B. Cây xoài  C. Cây bàng  D. Cây mít | Cây mít | Ông "cặm cụi đào hố, trồng những cây mít non". |
| 2 · cơ bản | [Văn bản: Cây bút chì] Vì sao nhân vật "tôi" bẻ đôi cây bút chì? A. Để vẽ được hai bức tranh cùng lúc  B. Vì cây bút đã bị gãy sẵn  C. Để chia cho bạn Minh dùng trong giờ kiểm tra  D. Vì bố bảo phải làm như vậy | Để chia cho bạn Minh dùng trong giờ kiểm tra | Minh quên mang bút trong giờ kiểm tra; "tôi" bẻ đôi bút, chuốt lại một nửa và đưa cho bạn. |
| 2 · cơ bản | [Văn bản: Ông lão trồng cây] Vì sao ông lão vẫn trồng cây dù biết mình khó được ăn quả? A. Ông không biết cây mít lâu ra quả  B. Ông trồng để giữ đất cho khỏi bị lấy  C. Ông trồng cho con cháu đời sau, như ông nội đã trồng cho ông  D. Ông muốn bán gỗ mít | Ông trồng cho con cháu đời sau, như ông nội đã trồng cho ông | "Ông trồng cây này cho các cháu, cũng như ông nội ông đã trồng cho ông." |
| 3 · nâng cao | [Văn bản: Cây bút chì] Câu nói của bố: "Cây bút ngắn đi một nửa, nhưng con thì vừa lớn thêm một chút đấy" có ý nghĩa gì? A. Biết chia sẻ với bạn giúp con trưởng thành hơn  B. Bố trách con làm hỏng bút  C. Bố sẽ mua cho con cây bút mới  D. Con đã cao thêm sau năm học | Biết chia sẻ với bạn giúp con trưởng thành hơn | "Lớn thêm" ở đây là lớn về tâm hồn, nhân cách: biết hi sinh cái mình quý để giúp bạn. |
| 3 · nâng cao | [Văn bản: Cây bút chì] Câu nói của bố: "Cây bút ngắn đi một nửa, nhưng con thì vừa lớn thêm một chút đấy" có ý nghĩa gì? A. Bố trách con làm hỏng bút  B. Con đã cao thêm sau năm học  C. Biết chia sẻ với bạn giúp con trưởng thành hơn  D. Bố sẽ mua cho con cây bút mới | Biết chia sẻ với bạn giúp con trưởng thành hơn | "Lớn thêm" ở đây là lớn về tâm hồn, nhân cách: biết hi sinh cái mình quý để giúp bạn. |

## Lớp 7

### Tục ngữ

Mã `v7.proverbs` · Học kì 2 · Vững sau ít nhất 8 câu · Cần trước: Thành ngữ

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Câu tục ngữ «Đói cho sạch, rách cho thơm.» có nghĩa là gì? A. Dù nghèo khổ vẫn giữ phẩm chất trong sạch  B. Đoàn kết tạo nên sức mạnh  C. Trời nhiều sao thì nắng, ít sao thì mưa  D. Trời có ráng màu mỡ gà là dấu hiệu sắp có bão | Dù nghèo khổ vẫn giữ phẩm chất trong sạch | «Đói cho sạch, rách cho thơm.»: dù nghèo khổ vẫn giữ phẩm chất trong sạch. |
| 1 · làm quen | Câu tục ngữ «Chuồn chuồn bay thấp thì mưa, / Bay cao thì nắng, bay vừa thì râm.» có nghĩa là gì? A. Người khá giả đùm bọc, giúp đỡ người khó khăn  B. Trời nhiều sao thì nắng, ít sao thì mưa  C. Kinh nghiệm dự báo thời tiết qua cách chuồn chuồn bay  D. Học hỏi từ bạn bè cũng rất quan trọng | Kinh nghiệm dự báo thời tiết qua cách chuồn chuồn bay | «Chuồn chuồn bay thấp thì mưa, / Bay cao thì nắng, bay vừa thì râm.»: kinh nghiệm dự báo thời tiết qua cách chuồn chuồn bay. |
| 2 · cơ bản | Câu tục ngữ nào khuyên hoặc nói về điều sau: «trời có ráng màu mỡ gà là dấu hiệu sắp có bão»? A. Có công mài sắt, có ngày nên kim.  B. Ráng mỡ gà, có nhà thì giữ.  C. Không thầy đố mày làm nên.  D. Học thầy không tày học bạn. | Ráng mỡ gà, có nhà thì giữ. | «Ráng mỡ gà, có nhà thì giữ.»: trời có ráng màu mỡ gà là dấu hiệu sắp có bão. |
| 2 · cơ bản | Câu tục ngữ nào khuyên hoặc nói về điều sau: «trời nhiều sao thì nắng, ít sao thì mưa»? A. Ráng mỡ gà, có nhà thì giữ.  B. Ăn quả nhớ kẻ trồng cây.  C. Không thầy đố mày làm nên.  D. Mau sao thì nắng, vắng sao thì mưa. | Mau sao thì nắng, vắng sao thì mưa. | «Mau sao thì nắng, vắng sao thì mưa.»: trời nhiều sao thì nắng, ít sao thì mưa. |
| 3 · nâng cao | Câu tục ngữ «Tấc đất, tấc vàng.» thuộc nhóm tục ngữ nào? A. Tục ngữ về lao động sản xuất  B. Tục ngữ về thiên nhiên  C. Tục ngữ về con người và xã hội | Tục ngữ về lao động sản xuất | «Tấc đất, tấc vàng.»: đất đai rất quý giá. |
| 3 · nâng cao | Câu tục ngữ «Mau sao thì nắng, vắng sao thì mưa.» thuộc nhóm tục ngữ nào? A. Tục ngữ về thiên nhiên  B. Tục ngữ về con người và xã hội  C. Tục ngữ về lao động sản xuất | Tục ngữ về thiên nhiên | «Mau sao thì nắng, vắng sao thì mưa.»: trời nhiều sao thì nắng, ít sao thì mưa. |

### Nhận biết thể thơ

Mã `v7.poem_form` · Học kì 1 · Vững sau ít nhất 8 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | [Văn bản: Buổi sáng] Bài thơ «Buổi sáng» (Học cùng biên soạn) được viết theo thể thơ nào? A. Thất ngôn tứ tuyệt Đường luật  B. Thơ bốn chữ  C. Thơ năm chữ  D. Song thất lục bát | Thơ năm chữ | Bài thơ có 4 dòng, số chữ mỗi dòng: 5, 5, 5, 5: thể thơ năm chữ. |
| 1 · làm quen | [Văn bản: Công cha như núi Thái Sơn] Bài ca dao «Công cha như núi Thái Sơn» được viết theo thể thơ nào? A. Thơ bốn chữ  B. Thất ngôn tứ tuyệt Đường luật  C. Song thất lục bát  D. Lục bát | Lục bát | Bài thơ có 4 dòng, số chữ mỗi dòng: 6, 8, 6, 8: thể lục bát. |
| 2 · cơ bản | [Văn bản: Bánh trôi nước] Bài thơ «Bánh trôi nước» (Hồ Xuân Hương) được viết theo thể thơ nào? A. Thơ bốn chữ  B. Thơ năm chữ  C. Lục bát  D. Thất ngôn tứ tuyệt Đường luật | Thất ngôn tứ tuyệt Đường luật | Bài thơ có 4 dòng, số chữ mỗi dòng: 7, 7, 7, 7: thể thất ngôn tứ tuyệt đường luật. |
| 2 · cơ bản | [Văn bản: Bánh trôi nước] Bài thơ «Bánh trôi nước» (Hồ Xuân Hương) được viết theo thể thơ nào? A. Lục bát  B. Thất ngôn bát cú Đường luật  C. Thất ngôn tứ tuyệt Đường luật  D. Thơ năm chữ | Thất ngôn tứ tuyệt Đường luật | Bài thơ có 4 dòng, số chữ mỗi dòng: 7, 7, 7, 7: thể thất ngôn tứ tuyệt đường luật. |
| 3 · nâng cao | [Văn bản: Bạn đến chơi nhà] Bài thơ trên có bao nhiêu câu, mỗi câu mấy chữ? A. 8 câu, mỗi câu 5 chữ  B. 4 câu, mỗi câu 7 chữ  C. 4 câu, mỗi câu 5 chữ  D. 8 câu, mỗi câu 7 chữ | 8 câu, mỗi câu 7 chữ | Đếm số dòng và số tiếng mỗi dòng: 7, 7, 7, 7, 7, 7, 7, 7. |
| 3 · nâng cao | [Văn bản: Qua Đèo Ngang] Bài thơ trên có bao nhiêu câu, mỗi câu mấy chữ? A. 4 câu, xen kẽ câu 6 chữ và câu 8 chữ  B. 4 câu, mỗi câu 7 chữ  C. 8 câu, mỗi câu 7 chữ  D. 4 câu, mỗi câu 5 chữ | 8 câu, mỗi câu 7 chữ | Đếm số dòng và số tiếng mỗi dòng: 7, 7, 7, 7, 7, 7, 7, 7. |

### Biện pháp tu từ hoán dụ, nói quá, nói giảm nói tránh, điệp ngữ

Mã `v7.rhetoric_advanced` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Biện pháp tu từ so sánh, nhân hoá, ẩn dụ

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Câu «Có bàn tay chăm chỉ, đất cằn cũng nở hoa.» sử dụng biện pháp tu từ nào? A. Nói quá  B. Nói giảm nói tránh  C. Hoán dụ  D. Điệp ngữ | Hoán dụ | Biện pháp hoán dụ. |
| 1 · làm quen | Câu «Cô ấy đẹp nghiêng nước nghiêng thành.» sử dụng biện pháp tu từ nào? A. Nói quá  B. Nói giảm nói tránh  C. Điệp ngữ  D. Hoán dụ | Nói quá | Biện pháp nói quá. |
| 2 · cơ bản | Câu nào sử dụng biện pháp tu từ nói giảm nói tránh? A. Lỗ mũi mười tám gánh lông.  B. Bài viết của em còn chưa được hay lắm.  C. Học, học nữa, học mãi.  D. Hai mắt chú mèo tròn như hai hòn bi ve. | Bài viết của em còn chưa được hay lắm. | «Bài viết của em còn chưa được hay lắm.» dùng biện pháp nói giảm nói tránh. |
| 2 · cơ bản | Câu nào sử dụng biện pháp tu từ điệp ngữ? A. Đi, đi mãi, đi cho đến ngày thành công.  B. Bạn ấy học chưa được chăm lắm.  C. Cả làng đổ ra đường đón đoàn bộ đội.  D. Chị gió vội vàng chạy qua cánh đồng. | Đi, đi mãi, đi cho đến ngày thành công. | «Đi, đi mãi, đi cho đến ngày thành công.» dùng biện pháp điệp ngữ. |
| 3 · nâng cao | Câu «Cô ấy đẹp nghiêng nước nghiêng thành.» sử dụng biện pháp tu từ nào? A. Ẩn dụ  B. Điệp ngữ  C. Nói giảm nói tránh  D. Nói quá | Nói quá | Biện pháp nói quá. |
| 3 · nâng cao | Câu «Tiếng cười của các bạn vang dội cả góc trời.» sử dụng biện pháp tu từ nào? A. Nói quá  B. Hoán dụ  C. So sánh  D. Nhân hoá | Nói quá | Biện pháp nói quá. |

## Lớp 8

### Yếu tố Hán Việt và nghĩa của từ Hán Việt

Mã `v8.sino_vietnamese` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Từ đơn, từ ghép, từ láy

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Yếu tố Hán Việt «giang» trong từ «trường giang» có nghĩa là gì? A. núi  B. tháng; mặt trăng  C. sông  D. nước (đất nước) | sông | «giang» nghĩa là «sông», như trong giang sơn, trường giang. |
| 1 · làm quen | Yếu tố Hán Việt «thủy» trong từ «thủy triều» có nghĩa là gì? A. đất  B. nước (chất lỏng)  C. lửa  D. mẹ | nước (chất lỏng) | «thủy» nghĩa là «nước (chất lỏng)», như trong thủy triều, thủy lợi, thủy điện. |
| 2 · cơ bản | Từ nào có yếu tố Hán Việt mang nghĩa «sông»? A. nhật thực  B. gia đình  C. nhân vật  D. trường giang | trường giang | «giang» nghĩa là «sông», như trong giang sơn, trường giang. |
| 2 · cơ bản | Từ nào có yếu tố Hán Việt mang nghĩa «bay»? A. đại dương  B. phi cơ  C. tiền sử  D. nguyệt thực | phi cơ | «phi» nghĩa là «bay», như trong phi công, phi cơ, phi hành. |
| 3 · nâng cao | Yếu tố Hán Việt «đồng» trong từ «đồng hương» có nghĩa là gì? A. trước  B. cùng  C. nhỏ  D. tháng; mặt trăng | cùng | Cùng một yếu tố có thể có nhiều nghĩa: «đồng» trong «đồng hương» là «cùng»; «đồng» trong «nhi đồng» là «trẻ em»; «đồng» trong «đồng thau» là «kim loại đồng». |
| 3 · nâng cao | Yếu tố Hán Việt «đồng» trong từ «đồng thau» có nghĩa là gì? A. nhỏ  B. trẻ em  C. đất  D. kim loại đồng | kim loại đồng | Cùng một yếu tố có thể có nhiều nghĩa: «đồng» trong «đồng hương» là «cùng»; «đồng» trong «nhi đồng» là «trẻ em»; «đồng» trong «đồng thau» là «kim loại đồng». |

### Đọc hiểu thơ (thơ Đường luật, ca dao)

Mã `v8.poem_reading` · Học kì 1 · Vững sau ít nhất 8 câu · Cần trước: Nhận biết thể thơ, Biện pháp tu từ so sánh, nhân hoá, ẩn dụ

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | [Văn bản: Bánh trôi nước] Bài thơ miêu tả chiếc bánh trôi nước để nói về ai? A. Trẻ em  B. Người thợ làm bánh  C. Người phụ nữ trong xã hội xưa  D. Người nông dân | Người phụ nữ trong xã hội xưa | Nhà thơ mượn hình ảnh chiếc bánh (lời xưng "thân em") để nói về vẻ đẹp và số phận người phụ nữ. |
| 1 · làm quen | [Văn bản: Bạn đến chơi nhà] Ai là người đến chơi nhà nhà thơ? A. Người đi chợ về  B. Một người bạn lâu năm  C. Người hàng xóm  D. Đứa cháu nhỏ | Một người bạn lâu năm | "Đã bấy lâu nay, bác tới nhà": "bác" là người bạn lâu ngày mới gặp. |
| 2 · cơ bản | [Văn bản: Qua Đèo Ngang] Hai câu thơ "Lom khom dưới núi, tiều vài chú, / Lác đác bên sông, chợ mấy nhà" gợi cảnh như thế nào? A. Cảnh đông vui, nhộn nhịp  B. Cảnh có sự sống con người nhưng thưa thớt, vắng vẻ  C. Cảnh hoàn toàn không có bóng người  D. Cảnh chợ phiên tấp nập | Cảnh có sự sống con người nhưng thưa thớt, vắng vẻ | Từ láy "lom khom", "lác đác" và các từ chỉ số lượng ít "vài", "mấy" cho thấy con người nhỏ bé, thưa thớt giữa núi đèo. |
| 2 · cơ bản | [Văn bản: Qua Đèo Ngang] Hai câu thơ "Lom khom dưới núi, tiều vài chú, / Lác đác bên sông, chợ mấy nhà" gợi cảnh như thế nào? A. Cảnh có sự sống con người nhưng thưa thớt, vắng vẻ  B. Cảnh hoàn toàn không có bóng người  C. Cảnh đông vui, nhộn nhịp  D. Cảnh chợ phiên tấp nập | Cảnh có sự sống con người nhưng thưa thớt, vắng vẻ | Từ láy "lom khom", "lác đác" và các từ chỉ số lượng ít "vài", "mấy" cho thấy con người nhỏ bé, thưa thớt giữa núi đèo. |
| 3 · nâng cao | [Văn bản: Bánh trôi nước] Câu thơ "Mà em vẫn giữ tấm lòng son" khẳng định điều gì? A. Chiếc bánh có nhân màu đỏ nên rất ngon  B. Người phụ nữ phải nghe theo người khác  C. Người phụ nữ muốn rời xa quê hương  D. Dù số phận bị người khác định đoạt, người phụ nữ vẫn giữ phẩm chất trong sáng, thuỷ chung | Dù số phận bị người khác định đoạt, người phụ nữ vẫn giữ phẩm chất trong sáng, thuỷ chung | "Tấm lòng son" là tấm lòng son sắt, trong sạch; chữ "mà" và "vẫn" nhấn mạnh sự kiên định dù "rắn nát mặc dầu tay kẻ nặn". |
| 3 · nâng cao | [Văn bản: Bạn đến chơi nhà] "Ta với ta" trong câu cuối bài này mang ý nghĩa gì? A. Sự cô đơn của nhà thơ  B. Sự tiếc nuối vì nghèo  C. Nỗi buồn vì bạn không đến  D. Tình bạn gắn bó, chân thành, không cần đến vật chất | Tình bạn gắn bó, chân thành, không cần đến vật chất | Khác với "ta với ta" trong "Qua Đèo Ngang", ở đây là hai người bạn hoà làm một: chỉ cần có nhau là đủ. |

## Lớp 9

### Đọc hiểu văn bản nghị luận (vấn đề, luận điểm, lí lẽ, bằng chứng)

Mã `v9.argument_reading` · Học kì 1 · Vững sau ít nhất 8 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | [Văn bản: Hãy tiết kiệm nước] Người viết kêu gọi điều gì? A. Xây thêm nhà máy nước  B. Chuyển đến vùng có nhiều nước  C. Mỗi người hãy tiết kiệm nước  D. Không dùng nước để tưới cây | Mỗi người hãy tiết kiệm nước | "Tiết kiệm nước là trách nhiệm của mỗi chúng ta... Hãy bắt đầu từ chính mình, ngay hôm nay." |
| 1 · làm quen | [Văn bản: Đọc sách mỗi ngày] Vấn đề được bàn luận trong văn bản là gì? A. Lịch sử ra đời của sách  B. Cách viết một cuốn sách hay  C. Lợi ích của việc đọc sách mỗi ngày  D. Tác hại của điện thoại thông minh | Lợi ích của việc đọc sách mỗi ngày | Câu nêu vấn đề: "đọc sách mỗi ngày vẫn là một thói quen quý giá đối với mỗi người". |
| 2 · cơ bản | [Văn bản: Đọc sách mỗi ngày] Câu "Nhiều nghiên cứu cho thấy người có thói quen đọc sách thường ghi nhớ tốt hơn và diễn đạt mạch lạc hơn" đóng vai trò gì? A. Bằng chứng  B. Câu kết luận  C. Câu chuyển đoạn  D. Luận đề | Bằng chứng | Câu dẫn kết quả nghiên cứu để chứng minh cho luận điểm "đọc sách rèn luyện khả năng tập trung". |
| 2 · cơ bản | [Văn bản: Đọc sách mỗi ngày] Câu "Nhiều nghiên cứu cho thấy người có thói quen đọc sách thường ghi nhớ tốt hơn và diễn đạt mạch lạc hơn" đóng vai trò gì? A. Câu chuyển đoạn  B. Bằng chứng  C. Luận đề  D. Câu kết luận | Bằng chứng | Câu dẫn kết quả nghiên cứu để chứng minh cho luận điểm "đọc sách rèn luyện khả năng tập trung". |
| 3 · nâng cao | [Văn bản: Đọc sách mỗi ngày] Đoạn văn cuối có tác dụng gì đối với lập luận của bài? A. Phủ định toàn bộ các ý trước đó  B. Đưa ra thêm một lợi ích của sách  C. Bổ sung một khía cạnh, tránh cách hiểu cực đoan về việc đọc sách  D. Kể một câu chuyện minh hoạ | Bổ sung một khía cạnh, tránh cách hiểu cực đoan về việc đọc sách | "Tuy nhiên, đọc sách không có nghĩa là đọc thật nhiều mà không chọn lọc": tác giả nhìn vấn đề nhiều chiều, đưa ra lời khuyên cụ thể. |
| 3 · nâng cao | [Văn bản: Hãy tiết kiệm nước] Trong đoạn cuối, người viết dùng cách lập luận nào với ý kiến "một gia đình tiết kiệm thì chẳng thay đổi được gì"? A. Bỏ qua ý kiến đó  B. Đồng tình với ý kiến đó  C. Giải thích ý kiến đó  D. Bác bỏ ý kiến đó | Bác bỏ ý kiến đó | Nêu ý kiến trái chiều rồi phản bác: "Nhưng biển lớn cũng được làm nên từ những giọt nước nhỏ." |

### Phương thức biểu đạt chính của văn bản

Mã `v9.expression_modes` · Học kì 1 · Vững sau ít nhất 8 câu

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | [Văn bản: Cánh đồng buổi sớm] Phương thức biểu đạt chính của văn bản trên là gì? A. Miêu tả  B. Nghị luận  C. Biểu cảm  D. Thuyết minh | Miêu tả | Văn bản chủ yếu dùng phương thức miêu tả. |
| 1 · làm quen | [Văn bản: Cây bút chì] Phương thức biểu đạt chính của văn bản trên là gì? A. Thuyết minh  B. Miêu tả  C. Biểu cảm  D. Tự sự | Tự sự | Văn bản chủ yếu dùng phương thức tự sự. |
| 2 · cơ bản | [Văn bản: Loài ong mật] Phương thức biểu đạt chính của văn bản trên là gì? A. Tự sự  B. Nghị luận  C. Biểu cảm  D. Thuyết minh | Thuyết minh | Văn bản chủ yếu dùng phương thức thuyết minh. |
| 2 · cơ bản | [Văn bản: Loài ong mật] Phương thức biểu đạt chính của văn bản trên là gì? A. Miêu tả  B. Nghị luận  C. Thuyết minh  D. Biểu cảm | Thuyết minh | Văn bản chủ yếu dùng phương thức thuyết minh. |
| 3 · nâng cao | [Văn bản: Đọc sách mỗi ngày] Phương thức biểu đạt chính của văn bản trên là gì? A. Thuyết minh  B. Nghị luận  C. Tự sự  D. Biểu cảm | Nghị luận | Văn bản chủ yếu dùng phương thức nghị luận. |
| 3 · nâng cao | [Văn bản: Đọc sách mỗi ngày] Phương thức biểu đạt chính của văn bản trên là gì? A. Thuyết minh  B. Biểu cảm  C. Tự sự  D. Nghị luận | Nghị luận | Văn bản chủ yếu dùng phương thức nghị luận. |

## Lớp 10

### Đọc hiểu văn bản thông tin

Mã `v10.info_reading` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Phương thức biểu đạt chính của văn bản

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | [Văn bản: Rừng ngập mặn] Theo văn bản, rừng ngập mặn mọc ở đâu? A. Quanh các hồ nước ngọt trong đất liền  B. Vùng đất ven biển, nơi nước mặn và nước ngọt gặp nhau  C. Trên các sườn núi cao  D. Giữa các sa mạc | Vùng đất ven biển, nơi nước mặn và nước ngọt gặp nhau | Câu mở đầu văn bản nêu định nghĩa này. |
| 1 · làm quen | [Văn bản: Rừng ngập mặn] Theo văn bản, rừng ngập mặn mọc ở đâu? A. Trên các sườn núi cao  B. Giữa các sa mạc  C. Vùng đất ven biển, nơi nước mặn và nước ngọt gặp nhau  D. Quanh các hồ nước ngọt trong đất liền | Vùng đất ven biển, nơi nước mặn và nước ngọt gặp nhau | Câu mở đầu văn bản nêu định nghĩa này. |
| 2 · cơ bản | [Văn bản: Loài ong mật] "Điệu nhảy" của ong thợ dùng để làm gì? A. Đuổi kẻ thù ra xa  B. Báo cho các con ong khác hướng và khoảng cách đến vườn hoa  C. Báo hiệu trời sắp mưa  D. Gọi ong chúa ra khỏi tổ | Báo cho các con ong khác hướng và khoảng cách đến vườn hoa | "Qua hướng và tốc độ của điệu nhảy, những con ong khác biết được vườn hoa ở hướng nào và cách tổ bao xa." |
| 2 · cơ bản | [Văn bản: Rừng ngập mặn] Đoạn văn thứ ba được trình bày theo cách nào? A. So sánh hai loại rừng  B. Liệt kê các lợi ích theo thứ tự  C. Nêu nguyên nhân rồi đến kết quả  D. Kể theo trình tự thời gian | Liệt kê các lợi ích theo thứ tự | Đoạn văn dùng "Thứ nhất", "Thứ hai", "Thứ ba" để liệt kê ba lợi ích. |
| 3 · nâng cao | [Văn bản: Rừng ngập mặn] Mục đích chính của văn bản là gì? A. Bày tỏ nỗi nhớ quê hương ven biển  B. Hướng dẫn cách nuôi tôm  C. Cung cấp hiểu biết về rừng ngập mặn và nhắc nhở việc bảo vệ rừng  D. Kể lại một chuyến đi tham quan rừng | Cung cấp hiểu biết về rừng ngập mặn và nhắc nhở việc bảo vệ rừng | Văn bản thông tin giới thiệu nơi phân bố, đặc điểm, lợi ích, rồi kết thúc bằng lời nhắc bảo vệ rừng. |
| 3 · nâng cao | [Văn bản: Loài ong mật] Vì sao từ "điệu nhảy" trong văn bản được đặt trong dấu ngoặc kép? A. Vì đó là lời nói của nhân vật  B. Vì người viết muốn chế giễu loài ong  C. Vì đó là tên một cuốn sách  D. Vì từ này được dùng theo nghĩa đặc biệt, không phải điệu nhảy thật của con người | Vì từ này được dùng theo nghĩa đặc biệt, không phải điệu nhảy thật của con người | Dấu ngoặc kép đánh dấu từ ngữ dùng với nghĩa đặc biệt (cách di chuyển của ong được gọi ví von là điệu nhảy). |

## Lớp 11

### Tác dụng của biện pháp tu từ

Mã `v11.rhetoric_effect` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Biện pháp tu từ hoán dụ, nói quá, nói giảm nói tránh, điệp ngữ, Đọc hiểu thơ (thơ Đường luật, ca dao)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Trong câu "Lòng mẹ bao la như biển cả", biện pháp so sánh có tác dụng gì? A. Làm nổi bật tình yêu thương rộng lớn, vô tận của mẹ  B. Tả màu xanh của biển  C. Cho thấy mẹ sống ở vùng biển  D. Nhấn mạnh sự nghiêm khắc của mẹ | Làm nổi bật tình yêu thương rộng lớn, vô tận của mẹ | Lấy cái cụ thể, rộng lớn (biển cả) để làm rõ cái trừu tượng (lòng mẹ). |
| 1 · làm quen | Trong câu "Lòng mẹ bao la như biển cả", biện pháp so sánh có tác dụng gì? A. Nhấn mạnh sự nghiêm khắc của mẹ  B. Tả màu xanh của biển  C. Làm nổi bật tình yêu thương rộng lớn, vô tận của mẹ  D. Cho thấy mẹ sống ở vùng biển | Làm nổi bật tình yêu thương rộng lớn, vô tận của mẹ | Lấy cái cụ thể, rộng lớn (biển cả) để làm rõ cái trừu tượng (lòng mẹ). |
| 2 · cơ bản | [Văn bản: Qua Đèo Ngang] Phép đối trong hai câu "Lom khom dưới núi, tiều vài chú, / Lác đác bên sông, chợ mấy nhà" có tác dụng gì? A. Làm cho cảnh vật đông vui hơn  B. Tạo sự cân đối, làm nổi bật cảnh thưa thớt, hoang vắng của núi đèo  C. Bộc lộ trực tiếp niềm vui của nhà thơ  D. Kể lại một sự việc theo thời gian | Tạo sự cân đối, làm nổi bật cảnh thưa thớt, hoang vắng của núi đèo | "Lom khom" đối "lác đác", "dưới núi" đối "bên sông", "tiều vài chú" đối "chợ mấy nhà": cảnh cân đối mà vắng vẻ. |
| 2 · cơ bản | [Văn bản: Qua Đèo Ngang] Phép đối trong hai câu "Lom khom dưới núi, tiều vài chú, / Lác đác bên sông, chợ mấy nhà" có tác dụng gì? A. Làm cho cảnh vật đông vui hơn  B. Bộc lộ trực tiếp niềm vui của nhà thơ  C. Kể lại một sự việc theo thời gian  D. Tạo sự cân đối, làm nổi bật cảnh thưa thớt, hoang vắng của núi đèo | Tạo sự cân đối, làm nổi bật cảnh thưa thớt, hoang vắng của núi đèo | "Lom khom" đối "lác đác", "dưới núi" đối "bên sông", "tiều vài chú" đối "chợ mấy nhà": cảnh cân đối mà vắng vẻ. |
| 3 · nâng cao | [Văn bản: Thu điếu (Câu cá mùa thu)] Câu thơ "Cá đâu đớp động dưới chân bèo" lấy động để tả tĩnh. Điều đó có tác dụng gì? A. Cho biết nhà thơ câu được nhiều cá  B. Làm cảnh thu trở nên ồn ào  C. Cho thấy ao có rất nhiều cá  D. Âm thanh rất nhỏ cũng nghe thấy được, làm nổi bật sự yên tĩnh tuyệt đối của cảnh thu | Âm thanh rất nhỏ cũng nghe thấy được, làm nổi bật sự yên tĩnh tuyệt đối của cảnh thu | Một tiếng cá đớp mồi khẽ khàng cũng vang lên được, vì không gian quá tĩnh lặng. |
| 3 · nâng cao | [Văn bản: Thu điếu (Câu cá mùa thu)] Câu thơ "Cá đâu đớp động dưới chân bèo" lấy động để tả tĩnh. Điều đó có tác dụng gì? A. Âm thanh rất nhỏ cũng nghe thấy được, làm nổi bật sự yên tĩnh tuyệt đối của cảnh thu  B. Cho biết nhà thơ câu được nhiều cá  C. Cho thấy ao có rất nhiều cá  D. Làm cảnh thu trở nên ồn ào | Âm thanh rất nhỏ cũng nghe thấy được, làm nổi bật sự yên tĩnh tuyệt đối của cảnh thu | Một tiếng cá đớp mồi khẽ khàng cũng vang lên được, vì không gian quá tĩnh lặng. |

## Lớp 12

### Thao tác lập luận (giải thích, chứng minh, phân tích, so sánh, bác bỏ, bình luận)

Mã `v12.argument_methods` · Học kì 1 · Vững sau ít nhất 10 câu · Cần trước: Đọc hiểu văn bản nghị luận (vấn đề, luận điểm, lí lẽ, bằng chứng)

| Độ khó | Câu hỏi | Đáp án | Công thức |
|---|---|---|---|
| 1 · làm quen | Đoạn văn sau chủ yếu sử dụng thao tác lập luận nào? «Đọc sách giúp ta hai điều: mở rộng hiểu biết về thế giới, và rèn khả năng suy nghĩ mạch lạc.» A. Bình luận  B. Bác bỏ  C. Giải thích  D. Phân tích | Phân tích | Thao tác phân tích. |
| 1 · làm quen | Đoạn văn sau chủ yếu sử dụng thao tác lập luận nào? «Lòng yêu nước của nhân dân ta được thể hiện rõ qua những cuộc kháng chiến: từ cụ già đến em nhỏ đều góp sức mình.» A. Bình luận  B. Phân tích  C. Chứng minh  D. Bác bỏ | Chứng minh | Thao tác chứng minh. |
| 2 · cơ bản | Đoạn nào sử dụng thao tác lập luận giải thích? A. Thói quen dùng điện thoại quá nhiều là điều đáng lo ngại; nó không xấu tự thân, nhưng cần được dùng có giới hạn.  B. Ai kiên trì đều có thể thành công: Thomas Edison đã thử hàng nghìn lần trước khi làm ra bóng đèn dùng được lâu.  C. Nói rằng một người tiết kiệm nước chẳng thay đổi được gì là sai, bởi biển lớn cũng được làm nên từ những giọt nước nhỏ.  D. "Uống nước nhớ nguồn" nghĩa là khi được hưởng thành quả, ta phải nhớ đến người đã làm ra nó. | "Uống nước nhớ nguồn" nghĩa là khi được hưởng thành quả, ta phải nhớ đến người đã làm ra nó. | Đoạn «"Uống nước nhớ nguồn" nghĩa là khi được hưởng thành quả, ta phải nhớ đến người đã làm ra nó.» dùng thao tác giải thích. |
| 2 · cơ bản | Đoạn nào sử dụng thao tác lập luận so sánh? A. Tự học là tự mình tìm tòi, suy nghĩ để hiểu và nắm vững kiến thức, không chờ ai nhắc nhở.  B. Đọc sách giúp ta hai điều: mở rộng hiểu biết về thế giới, và rèn khả năng suy nghĩ mạch lạc.  C. Cũng viết về mùa thu, nhưng thơ Nguyễn Khuyến tĩnh lặng, còn nhiều bài thơ khác lại rộn ràng.  D. Lòng yêu nước của nhân dân ta được thể hiện rõ qua những cuộc kháng chiến: từ cụ già đến em nhỏ đều góp sức mình. | Cũng viết về mùa thu, nhưng thơ Nguyễn Khuyến tĩnh lặng, còn nhiều bài thơ khác lại rộn ràng. | Đoạn «Cũng viết về mùa thu, nhưng thơ Nguyễn Khuyến tĩnh lặng, còn nhiều bài thơ khác lại rộn ràng.» dùng thao tác so sánh. |
| 3 · nâng cao | Đoạn văn sau chủ yếu sử dụng thao tác lập luận nào? «Câu tục ngữ "Đói cho sạch, rách cho thơm" đến nay vẫn còn nguyên giá trị, nhất là khi con người dễ bị cám dỗ bởi vật chất.» A. Bình luận  B. Giải thích  C. So sánh  D. Chứng minh | Bình luận | Thao tác bình luận. |
| 3 · nâng cao | Đoạn văn sau chủ yếu sử dụng thao tác lập luận nào? «Có người cho rằng học giỏi chỉ cần thông minh. Nhưng thực tế, nhiều người thông minh mà lười học vẫn thất bại.» A. Chứng minh  B. Phân tích  C. Bình luận  D. Bác bỏ | Bác bỏ | Thao tác bác bỏ. |

## Luyện viết

### Bảng kiểm (AI nhận xét theo các câu hỏi này)

**ke_chuyen**

1. Nội dung: Câu chuyện có đúng yêu cầu của đề và có đủ mở đầu, diễn biến, kết thúc không?
2. Trình tự: Các sự việc có được kể theo thứ tự hợp lí, có từ ngữ nối (đầu tiên, sau đó, cuối cùng…) không?
3. Chi tiết: Có chi tiết cụ thể về lời nói, hành động, cảm xúc của nhân vật không?
4. Diễn đạt: Câu có đúng ngữ pháp, dùng từ chính xác, viết đúng chính tả và dấu câu không?

**mieu_ta**

1. Nội dung: Bài có tả đúng đối tượng đề yêu cầu và nêu được đặc điểm nổi bật không?
2. Trình tự tả: Bài có tả theo một trình tự hợp lí (từ bao quát đến chi tiết, theo không gian hoặc thời gian) không?
3. Hình ảnh: Có hình ảnh cụ thể, cảm nhận bằng nhiều giác quan, có so sánh hoặc nhân hoá không?
4. Diễn đạt: Câu có đúng ngữ pháp, dùng từ chính xác, viết đúng chính tả và dấu câu không?

**bieu_cam**

1. Cảm xúc: Bài có nêu rõ tình cảm, suy nghĩ của người viết về đối tượng không?
2. Bố cục: Bài có đủ mở bài, thân bài, kết bài và cảm xúc phát triển mạch lạc không?
3. Kỉ niệm, chi tiết: Cảm xúc có gắn với kỉ niệm, việc làm, chi tiết cụ thể không?
4. Diễn đạt: Câu có đúng ngữ pháp, dùng từ chính xác, viết đúng chính tả và dấu câu không?

**thuyet_minh**

1. Thông tin: Bài có giới thiệu đủ những ý chính về đối tượng (đặc điểm, cấu tạo, công dụng…) không?
2. Trình tự: Các ý có được sắp xếp theo một trình tự rõ ràng không?
3. Cách thuyết minh: Có dùng định nghĩa, ví dụ, số liệu, so sánh hoặc phân loại để làm rõ không?
4. Diễn đạt: Lời văn có khách quan, rõ ràng, đúng ngữ pháp và chính tả không?

**nghi_luan_xa_hoi**

1. Luận điểm: Bài có nêu rõ ý kiến của người viết về vấn đề, đúng hướng của đề không?
2. Lập luận: Có câu nêu vấn đề, các lí lẽ nối với nhau chặt chẽ và có câu (đoạn) kết không?
3. Lí lẽ và dẫn chứng: Có lí lẽ thuyết phục và dẫn chứng cụ thể, gần gũi để làm rõ ý kiến không?
4. Diễn đạt: Câu có đúng ngữ pháp, dùng từ chính xác, viết đúng chính tả và dấu câu không?

**cam_nhan_van_ban**

1. Cảm nhận: Bài có nêu rõ cảm nhận, đánh giá chính về nội dung và nghệ thuật của văn bản không?
2. Bố cục: Có câu (đoạn) mở nêu văn bản và ý chính, phần giữa phân tích, và câu (đoạn) kết không?
3. Dẫn chứng từ văn bản: Có trích từ ngữ, hình ảnh, câu văn hoặc câu thơ trong văn bản để làm rõ cảm nhận không?
4. Diễn đạt: Câu có đúng ngữ pháp, dùng từ chính xác, viết đúng chính tả và dấu câu không?

### Đề viết

| Lớp | Dạng | Bảng kiểm | Số chữ | Đề | Văn bản |
|---|---|---|---|---|---|
| 2–3 | Đoạn văn | ke_chuyen | 30–90 | Viết 4–5 câu kể về một việc em đã làm để giúp đỡ người thân trong gia đình. |  |
| 2–3 | Đoạn văn | mieu_ta | 30–90 | Viết 4–5 câu tả một đồ chơi mà em yêu thích. |  |
| 3–5 | Đoạn văn | mieu_ta | 60–160 | Viết đoạn văn (6–8 câu) tả một con vật nuôi trong nhà em hoặc nhà người quen. |  |
| 3–5 | Đoạn văn | ke_chuyen | 60–160 | Viết đoạn văn kể lại một lần em được thầy cô hoặc bố mẹ khen. Nhớ kể việc em đã làm và cảm xúc của em. |  |
| 4–5 | Bài văn | mieu_ta | 150–380 | Viết bài văn tả cảnh ngôi trường của em vào một buổi sáng trước giờ vào lớp. |  |
| 4–5 | Bài văn | mieu_ta | 150–380 | Viết bài văn tả một người thân trong gia đình em (ông, bà, bố, mẹ, anh, chị…). |  |
| 6–7 | Bài văn | ke_chuyen | 300–650 | Viết bài văn kể lại một trải nghiệm đáng nhớ của em. Bài viết cần nêu được điều em rút ra sau trải nghiệm đó. |  |
| 6–7 | Đoạn văn | cam_nhan_van_ban | 110–220 | Đọc truyện bên trên. Viết đoạn văn (khoảng 150 chữ) nêu suy nghĩ của em về nhân vật ông lão. | ong_lao_trong_cay |
| 6–7 | Đoạn văn | cam_nhan_van_ban | 110–220 | Đọc bài thơ bên trên. Viết đoạn văn (khoảng 150 chữ) ghi lại cảm xúc của em về bài thơ, có trích ít nhất một câu thơ. | mua_dau_mua |
| 7–8 | Bài văn | bieu_cam | 300–650 | Viết bài văn biểu cảm về một người mà em yêu quý. |  |
| 7–9 | Đoạn văn | nghi_luan_xa_hoi | 130–260 | Viết đoạn văn (khoảng 150–200 chữ) trình bày ý kiến của em về việc học sinh dùng điện thoại thông minh. |  |
| 6–9 | Đoạn văn | thuyet_minh | 130–260 | Viết đoạn văn (khoảng 150–200 chữ) thuyết minh về một đồ dùng học tập quen thuộc (cây bút, chiếc cặp, cuốn vở…). |  |
| 8–9 | Đoạn văn | cam_nhan_van_ban | 150–260 | Viết đoạn văn (khoảng 200 chữ) nêu cảm nhận của em về hình ảnh người phụ nữ trong bài thơ «Bánh trôi nước». | banh_troi_nuoc |
| 9–10 | Bài văn | nghi_luan_xa_hoi | 350–750 | Viết bài văn nghị luận (khoảng 400–600 chữ) bàn về ý nghĩa của lòng biết ơn trong cuộc sống. |  |
| 10–12 | Đoạn văn | nghi_luan_xa_hoi | 160–260 | Viết đoạn văn nghị luận (khoảng 200 chữ) bàn về ý nghĩa của việc biết lắng nghe trong cuộc sống. |  |
| 10–12 | Đoạn văn | nghi_luan_xa_hoi | 160–260 | Viết đoạn văn nghị luận (khoảng 200 chữ) trình bày suy nghĩ của em về cách người trẻ đối diện với thất bại. |  |
| 10–12 | Đoạn văn | cam_nhan_van_ban | 160–260 | Viết đoạn văn (khoảng 200 chữ) phân tích bức tranh mùa thu làng quê trong bài thơ «Thu điếu». | thu_dieu |
| 11–12 | Bài văn | nghi_luan_xa_hoi | 500–950 | Viết bài văn nghị luận (khoảng 600 chữ) bàn về trách nhiệm của người trẻ đối với môi trường sống. |  |
