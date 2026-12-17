# Học cùng — learning content

Content the hoccung-backend reads at start-up. No code lives here.

| Path | What it holds |
|---|---|
| `curriculum/<subject>.yaml` | Skill graph per subject, following GDPT 2018: code, grade, name, prerequisites |
| `evals/math-300.jsonl` | Frozen maths eval set: 300 questions over every skill and difficulty, keys from SymPy. Rebuild only on purpose (`python -m app.evals.math_eval build` in the backend), since results are compared over time |
| `items/` | (later) reviewed question bank |
| `sources/` | (later) licensed source manifests for the tutor's citations: URL, licence, version |

## Rules

- Every skill in `curriculum/math.yaml` needs a question generator with the same code in `hoccung-backend/app/learning/generators.py`. The backend checks this at start-up and refuses to run if one is missing, a prerequisite is unknown, or prerequisites form a cycle.
- Skill codes are permanent: learners' mastery is stored by code. To rename a skill, change `name` and keep `code`.
- Only openly licensed or self-written material (plan §10).

## How the backend finds this folder

`HOCCUNG_CONTENT_DIR`, defaulting to `../hoccung-content` next to the backend checkout. In Docker, mount this repo read-only and point the variable at it.
