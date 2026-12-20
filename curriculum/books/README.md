# Bộ sách (textbook series)

The chapters and lessons of each textbook series, per grade, with the school weeks (1–35)
each lesson is taught in and the practice skills (`curriculum/<subject>.yaml`) it uses.
Học cùng uses them to know which lesson a learner's class is on this week, so practice and
suggestions start there; the learner or a parent can say the class is on another chapter.

- `math/kntt.yaml` – Kết nối tri thức với cuộc sống
- `math/ctst.yaml` – Chân trời sáng tạo
- `math/cd.yaml` – Cánh diều

`math/source/` holds the researched tables of contents (lesson names from the books' mục
lục; weeks from teachers' sample kế hoạch dạy học, so ±1 week). The comments at the top of
each file list the sources and what is uncertain. `map_lessons.py` builds `math/<series>.yaml`
from them with lesson-name rules:

    python map_lessons.py math/source math 1,2,3,4,5

Teachers: please check the lesson names, the weeks, and the skills of each lesson. Edit
`math/<series>.yaml` directly, or fix a rule in `map_lessons.py` and run it again.
