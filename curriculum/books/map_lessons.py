"""Map textbook lessons to practice skills, by lesson-name rules per grade.

usage: python map_lessons.py <books dir> <out dir> <grades e.g. 1,2>
Writes <out>/<series>.yaml (hoccung-content/curriculum/books/math). Teaching lessons get the
skills of the first matching rule; review lessons ("Ôn tập", "Luyện tập chung", "Em làm được
những gì?", "Thực hành và trải nghiệm") the skills taught so far in the chapter, or, in a
review chapter, in the grade.
"""

import io
import re
import sys
from pathlib import Path

import yaml

RULES: dict[int, list[tuple[str, list[str]]]] = {
    1: [
        (r"lớp 1 của em", []),
        (r"vị trí|khối|trên – dưới|phải – trái", ["m1.solids_position"]),
        (r"hình tròn|hình vuông|hình tam giác|xếp hình|lắp ghép|một số hình", ["m1.shapes_2d"]),
        (r"tách|gộp|mấy và mấy", ["m1.split_10"]),
        (r"nhiều hơn|ít hơn|bằng nhau|các dấu", ["m1.compare_10"]),
        (r"so sánh số có hai chữ số|^so sánh các số$|so sánh các số trong phạm vi 100", ["m1.compare_100"]),
        (r"cộng, trừ các số tròn chục", ["m1.add_sub_100_no_carry"]),
        (r"các số 1\d, |các số 10, 20", ["m1.numbers_100"]),
        (r"so sánh", ["m1.compare_10"]),
        (r"dạng|số có hai chữ số với|cho số có", ["m1.add_sub_100_no_carry"]),
        (r"bảng các số|số có hai chữ số|chục|các số đến (20|40|100)", ["m1.numbers_100"]),
        (r"^(các )?số \d|^các số \d", ["m1.numbers_10"]),
        (r"phép cộng|phép trừ|bảng cộng|cộng bằng|trừ bằng", ["m1.add_sub_10"]),
        (r"dài|xăng-ti-mét", ["m1.length_cm"]),
        (r"giờ|đồng hồ|ngày trong tuần|lịch", ["m1.clock_days"]),
    ],
    2: [
        (r"ôn tập các số đến 100$", ["m2.review_100"]),
        (r"ôn tập (về )?phép cộng, phép trừ \(không nhớ\)", ["m1.add_sub_100_no_carry"]),
        (r"(có nhớ\)|qua 10\)).*phạm vi 20", ["m2.add_sub_20_carry"]),
        (r"tia số|liền trước|ước lượng", ["m2.review_100"]),
        (r"(phép cộng|phép trừ).*1 ?000", ["m2.add_sub_1000"]),
        (r"có nhớ|tổng là số tròn chục|số bị trừ là số tròn chục", ["m2.add_sub_100_carry"]),
        (r"thừa số|số bị chia|^phép nhân$|^phép chia$|tổng các số hạng bằng nhau", ["m2.mul_div_terms"]),
        (r"bảng nhân|bảng chia", ["m2.mul_div_2_5"]),
        (r"^(làm quen với )?phép (nhân|chia)", ["m2.mul_div_terms"]),
        (r"số hạng|số bị trừ|hơn, kém|ít hơn bao nhiêu|thành phần của phép cộng", ["m2.terms_add_sub"]),
        (r"qua 10|bảng cộng|bảng trừ|cộng với một số|trừ đi một số|tổng bằng 10|hiệu bằng 10", ["m2.add_sub_20_carry"]),
        (r"bài toán|em giải", ["m2.more_less"]),
        (r"ki-lô-gam|lít|nặng hơn|đựng", ["m2.kg_litre"]),
        (r"gấp khúc", ["m2.broken_line", "m2.count_shapes"]),
        (r"khối", ["m2.solids"]),
        (r"điểm|đoạn thẳng|đường thẳng|tứ giác|thẳng hàng|gấp, cắt|xếp hình", ["m2.count_shapes"]),
        (r"đồng hồ.*lịch|xem đồng hồ, xem lịch", ["m2.clock", "m2.calendar"]),
        (r"giờ|đồng hồ", ["m2.clock"]),
        (r"tháng|lịch", ["m2.calendar"]),
        (r"khối", ["m2.solids"]),
        (r"ba chữ số|tổng các trăm|tròn trăm, tròn chục", ["m2.place_value_1000"]),
        (r"đơn vị, chục, trăm|từ 1\d\d đến|^các số trong phạm vi 1 ?000$", ["m2.numbers_1000"]),
        (r"đề-xi-mét|mét|đo độ dài|gang tay", ["m2.length_units"]),
        (r"tiền", ["m2.money"]),
        (r"thu thập|biểu đồ|có thể|chắc chắn|kiểm đếm", ["m2.data_chance"]),
    ],
    3: [
        (r"ôn tập các số đến 1 ?000$", ["m2.place_value_1000"]),
        (r"ôn tập phép cộng, phép trừ trong phạm vi 1 ?000$", ["m2.add_sub_1000"]),
        (r"cộng nhẩm|trừ nhẩm", ["m2.add_sub_1000"]),
        (r"tìm thành phần|tìm số hạng|tìm số bị|tìm thừa số|tìm số chia", ["m3.find_component"]),
        (r"bảng nhân|bảng chia", ["m3.mul_div_tables"]),
        (r"một phần (mấy|hai|ba|tư|năm|sáu|bảy|tám|chín)", ["m3.fraction_of"]),
        (r"chu vi|diện tích|xăng-ti-mét vuông", ["m3.perimeter_area"]),
        (r"trung điểm|điểm ở giữa|hình tròn|bán kính|góc|tam giác|tứ giác|hình chữ nhật|hình vuông|vẽ|khối|xếp hình", ["m3.geometry_basic"]),
        (r"gấp (một số|lên)|giảm (một số|đi)|gấp mấy lần|lớn gấp", ["m3.times_more_less"]),
        (r"có dư|chia hết", ["m3.div_remainder"]),
        (r"(nhân|chia).*(bốn|năm) chữ số|(nhân|chia).*(10 ?000|100 ?000)", ["m3.mul_div_100000"]),
        (r"(cộng|trừ).*(10 ?000|100 ?000)", ["m3.add_sub_100000"]),
        (r"hai bước|hai phép tính", ["m3.two_step_problem"]),
        (r"mi-li-mét|gam|mi-li-lít|nhiệt độ|độ c", ["m3.units_small"]),
        (r"biểu thức|tính giá trị", ["m3.order_of_operations"]),
        (r"^nhân|phép nhân|nhân số|nhân với", ["m3.mul_by_one_digit"]),
        (r"^chia|phép chia|chia số|chia cho", ["m3.div_by_one_digit"]),
        (r"(bốn|năm) chữ số|10 ?000|100 ?000|chục nghìn|trăm nghìn|la mã|làm tròn|so sánh các số|các số có", ["m3.numbers_100000"]),
        (r"đồng hồ|tháng|năm|tiền|lịch|xem giờ", ["m3.clock_month_money"]),
        (r"số liệu|bảng|khả năng|thống kê|xác suất|sự kiện", ["m3.data_table"]),
    ],
    4: [
        (r"ôn tập các số đến 100 ?000", ["m3.numbers_100000"]),
        (r"ôn tập (các )?phép tính trong phạm vi 100 ?000", ["m3.add_sub_100000", "m3.mul_div_100000"]),
        (r"biểu thức", ["m4.letter_expr"]),
        (r"ba bước", ["m4.three_step_problem"]),
        (r"vuông góc|song song|bình hành|hình thoi|xếp hình|vẽ hình", ["m4.lines_shapes"]),
        (r"góc", ["m4.angles"]),
        (r"tổng và hiệu", ["m4.sum_difference"]),
        (r"trung bình cộng", ["m4.average"]),
        (r"rút về đơn vị", ["m4.unitary"]),
        (r"số liệu|biểu đồ|sự kiện|thống kê|xác suất", ["m4.statistics"]),
        (r"rút gọn", ["m4.fraction_simplify"]),
        (r"phân số của một số", ["m4.fraction_of_number"]),
        (r"(cộng|trừ).*phân số", ["m4.fraction_add_sub"]),
        (r"(nhân|chia) phân số", ["m4.fraction_mul_div"]),
        (r"phân số|quy đồng|mẫu số", ["m4.fraction_concept"]),
        (r"yến|tạ|tấn|mét vuông|giây|thế kỉ|đơn vị đo|đo khối lượng|đo diện tích|đo thời gian", ["m4.units"]),
        (r"tính chất|10, 100|10; 100|tính nhanh|thuận tiện|ước lượng tính", ["m4.properties"]),
        (r"^phép cộng|^phép trừ|cộng các số|trừ các số", ["m4.add_sub_large"]),
        (r"^nhân|^chia|nhân với|chia cho|nhân các số|chia hai số|thương", ["m4.mul_div_multi_digit"]),
        (r"chẵn|lẻ|hàng và lớp|chữ số|triệu|1 ?000 ?000|dãy số|làm tròn|so sánh các số|lớp|số tự nhiên", ["m4.numbers_large"]),
    ],
    5: [
        (r"ôn tập (về )?số tự nhiên$", ["m4.numbers_large"]),
        (r"ôn tập (về )?(các )?phép tính với số tự nhiên", ["m4.add_sub_large", "m4.mul_div_multi_digit"]),
        (r"ôn tập (về )?phân số$", ["m4.fraction_concept", "m4.fraction_simplify"]),
        (r"ôn tập (về )?(các )?phép tính với phân số", ["m4.fraction_add_sub", "m4.fraction_mul_div"]),
        (r"dưới dạng số thập phân", ["m5.decimal_concept"]),
        (r"^thời gian$", ["m5.motion"]),
        (r"bốn bước|ba bước", ["m4.three_step_problem"]),
        (r"quan hệ phụ thuộc|rút về đơn vị", ["m4.unitary"]),
        (r"phân số thập phân|hỗn số|khác mẫu", ["m5.fraction_review"]),
        (r"10, 100|0,1|10; 100", ["m5.decimal_shift"]),
        (r"(cộng|trừ).*số thập phân", ["m5.decimal_add_sub"]),
        (r"(nhân|chia).*số thập phân", ["m5.decimal_mul_div"]),
        (r"ki-lô-mét vuông|héc-ta|đo diện tích", ["m5.area_units"]),
        (r"quạt|số lần|sự kiện|thống kê|số liệu|xác suất", ["m5.pie_chart_freq"]),
        (r"tổng và tỉ số|hiệu và tỉ số|tổng hoặc hiệu", ["m5.sum_diff_ratio"]),
        (r"phần trăm|máy tính", ["m5.percent"]),
        (r"tỉ số|tỉ lệ", ["m5.ratio_scale"]),
        (r"khối|đo thể tích|thể tích của một hình", ["m5.volume_units"]),
        (r"xung quanh|toàn phần|thể tích|khai triển|hình hộp|lập phương|hình trụ", ["m5.box_area_volume"]),
        (r"vận tốc|quãng đường|chuyển động", ["m5.motion"]),
        (r"thời gian", ["m5.time_units"]),
        (r"tam giác|hình thang", ["m5.area_triangle_trapezoid"]),
        (r"hình tròn|đường tròn", ["m5.circle"]),
        (r"số thập phân|làm tròn", ["m5.decimal_concept"]),
    ],
}

REVIEW = re.compile(r"ôn tập|ôn lại|luyện tập|em làm được|em vui học|thực hành và trải nghiệm|^thực hành$")


def skills_for(grade: int, name: str) -> list[str] | None:
    low = name.lower().strip()
    for pattern, skills in RULES[grade]:
        if re.search(pattern, low):
            return skills
    return None


def main() -> None:
    src, out, grades = Path(sys.argv[1]), Path(sys.argv[2]), [int(g) for g in sys.argv[3].split(",")]
    out.mkdir(parents=True, exist_ok=True)
    unmatched = []
    for series in ("kntt", "ctst", "cd"):
        path = src / f"{series}.yaml"
        if not path.exists():
            continue
        raw = yaml.safe_load(io.open(path, encoding="utf-8"))
        result = {"series": series, "name": raw.get("name"), "grades": {}}
        for grade in grades:
            chapters = raw["grades"].get(grade) or raw["grades"].get(str(grade)) or []
            grade_so_far: list[str] = []
            built = []
            for c in chapters:
                chapter_so_far: list[str] = []
                review_chapter = "ôn tập" in c["name"].lower()
                lessons = []
                for lesson in c["lessons"]:
                    name = str(lesson["name"])
                    skills = skills_for(grade, name)
                    if skills is None:
                        if REVIEW.search(name.lower()):
                            pool = chapter_so_far if chapter_so_far and not review_chapter else grade_so_far
                            skills = list(pool)
                        else:
                            unmatched.append(f"{series} {grade} {c['chapter']}.{lesson['n']} {name}")
                            skills = []
                    for s in skills:
                        if s not in chapter_so_far:
                            chapter_so_far.append(s)
                        if s not in grade_so_far:
                            grade_so_far.append(s)
                    entry = {"n": lesson["n"], "name": name}
                    if lesson.get("weeks"):
                        entry["weeks"] = lesson["weeks"]
                    entry["skills"] = skills
                    lessons.append(entry)
                ch = {"chapter": c["chapter"], "name": c["name"], "volume": c.get("volume", 1)}
                if c.get("book_label"):
                    ch["book_label"] = c["book_label"]
                ch["lessons"] = lessons
                built.append(ch)
            result["grades"][grade] = built
        header = "".join(
            line + "\n" for line in path.read_text(encoding="utf-8").splitlines() if line.startswith("#")
        )
        text = yaml.safe_dump(result, allow_unicode=True, sort_keys=False, width=120)
        (out / f"{series}.yaml").write_text(header + text, encoding="utf-8")
    print("\n".join(unmatched) or "all matched")


if __name__ == "__main__":
    main()
