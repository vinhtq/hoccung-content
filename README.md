# Học cùng — learning content

Content the hoccung-backend reads at start-up. No code lives here.

| Path | What it holds |
|---|---|
| `curriculum/<subject>.yaml` | Skill graph per subject, following GDPT 2018: code, grade, name, prerequisites. Ready: `math.yaml` (lớp 1–12), `physics.yaml` (lớp 6–12), `chemistry.yaml` (lớp 7–12), `literature.yaml` (Ngữ văn, lớp 2–12) |
| `literature/` | Ngữ văn source material: `passages.yaml` (reading texts; `origin` says whether Học cùng wrote it, it is folk, or it is quoted from a published text, which must be checked against the textbook), `wordlists.yaml` (spelling, word types, synonyms, antonyms, idioms, proverbs, Hán Việt, rhetoric…), `bank.yaml` (hand-written reading questions with an explanation), `writing_tasks.yaml` (writing practice: the four-point checklist per kind of writing and the tasks, with grade range, form and word range) |
| `review/<subject>.md`, `review/<subject>.csv` | **For teachers to review**: every skill with two sample questions per difficulty, answer keys, formulas and the rules the app follows. Read the `.md`; write verdicts in the `.csv` (opens in Excel / Google Sheets, columns «Nhận xét» and «Góp ý»). Generated: `uv run python -m app.learning.review_export` in the backend, re-run after changing a skill or generator |
| `evals/math-300.jsonl` | Frozen maths eval set: 300 questions over every skill and difficulty, keys from SymPy. Rebuild only on purpose (`python -m app.evals.math_eval build` in the backend), since results are compared over time |
| `faq/facts.yaml` | Questions with a fixed answer (mặt trời mọc hướng nào, 1 giờ có bao nhiêu phút…): the server answers them at once, without the AI. **Teachers check** `review/faq.md` (generated: `uv run python -m app.orchestrator.faq --export` in the backend) |
| `items/` | (later) reviewed question bank |
| `sources/` | (later) licensed source manifests for the tutor's citations: URL, licence, version |

## Rules

- Every skill in `curriculum/<subject>.yaml` needs a question generator with the same code in the backend (`app/learning/generators.py` for maths, `gen_physics.py` for physics, `gen_chemistry.py` for chemistry, `gen_literature.py` for Ngữ văn). The backend checks this at start-up and refuses to run if one is missing, a prerequisite is unknown, or prerequisites form a cycle.
- Skill codes start with the subject letter (`m…` maths, `p…` physics, `c…` chemistry, `v…` Ngữ văn) and are unique across subjects. `prereqs` stay within the subject; physics and chemistry list the maths they lean on in `math_basis`.
- Skill codes are permanent: learners' mastery is stored by code. To rename a skill, change `name` and keep `code`.
- Only openly licensed or self-written material (plan §10).

## How the backend finds this folder

`HOCCUNG_CONTENT_DIR`, defaulting to `../hoccung-content` next to the backend checkout. In Docker, mount this repo read-only and point the variable at it.
