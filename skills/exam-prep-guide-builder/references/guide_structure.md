# Study-guide structure & templates

This file holds the output formats. Read it when you reach the "write the guide"
stage. Pick the layout that fits the material (see "One file vs several").

---

## One file vs several

Let the volume decide:

- **One combined `.md`** when there are only a handful of exams, or a single
  topic area. Easier to navigate, nothing to cross-link.
- **Several files** when the material is large (e.g. many years × many topics,
  plus lecture slides). A good split is:
  - `<course>考古題完整詳解.md` — per-topic full solutions (the main deliverable)
  - `<course>講義範例詳解.md` — lecture examples + background (only if slides given)
  - `<course>速查總覽.md` — a short cheat-sheet of answers/formulas
  When you split, put a 3-line "which file is which" pointer at the top of each.

Figures live in an `images/` folder beside the `.md` (subfolder `images/lec/`
for lecture figures keeps things tidy). Reference them with relative paths so
the links work when the folder is moved.

---

## The core unit: one topic entry

Exams repeat the same question *types* across years. Organizing by **topic**
(not by year) lets you solve each type once, in full, and show its frequency.
Use this template for every topic, ordered most-frequent first:

```markdown
# 題型 N：<topic name>   <stars by frequency>

**📊 出現頻率：X/Y 卷** ｜ 出現於：2018Q1, 2019Q2, ...
**📖 講義對應：** [<lecture doc>](...) 範例K（LecXX pYY）— 觀念去這裡找
                  (omit this line if no slides were provided)

## 📝 完整題目敘述
<full problem statement — verbatim enough to solve without the original.
 Include code listings, latency/timing tables, given values. Embed the
 problem figure if there is one:>
![<caption>](images/....png)

## 🔧 詳細解題過程
<step by step. Show the formula, then plug in numbers, then the arithmetic.
 NOT one line. Explain *why* each step, so the reader learns the method, not
 just the answer. Embed intermediate figures/tables where they clarify.>

## ✅ 答案
<the final answer(s), clearly stated. Mark provenance — see below.>

## 📌 跨年差異 / 變體
<how the same question changed across years: different numbers, extra parts.>
```

### Mark derived vs given answers

The reader must know which answers are trustworthy. Use a clear convention and
state it once near the top of the guide:

- `✅ 答案（解答卷）：…` — taken from a provided answer key / handwritten solution.
- `🧮 答案（自行推導）：…` — worked out by you because no key was given.
- `⚠️ 存疑：…` — you derived it but aren't fully confident; flag what's uncertain.

Never silently present a derived answer as if it came from an official key.

---

## Required front matter

Start the main guide with:

1. **Source list** — which exams (years) and which slide decks were ingested.
2. **Frequency table** — every topic ranked by how many exams it appears in.
   This is the single most useful artifact for a student deciding what to study.

```markdown
| 排名 | 題型 | 次數/Y卷 | 出現於 | 講義對應 |
|---|---|---|---|---|
| 1 | 迴圈微架構效能 | 7/7 ⭐⭐⭐ | 2018Q1, 2019Q2, ... | 範例3,7 |
```

---

## Required back matter: the coverage index

End with a table mapping **every individual exam question** to its topic and
(if slides given) its lecture section. This is what guarantees nothing was
dropped and every question has a concept home:

```markdown
| 年 | 題號 | 題型 | 講義對應 |
|---|---|---|---|
| 2018 | Q1 | 迴圈微架構 | 範例3,7 |
| 2018 | Q2 | 多執行緒 | 範例23 |
```

Build the `--expect` list for `verify_guide.py coverage` directly from this
table's (年,題號) pairs, so the script can confirm none were lost.

---

## Lecture-example doc (only when slides are provided)

If slides are given, a companion doc turns the *teaching* material into a
reference the solutions can point back to. Per lecture:

- A short **前情提要 / background** section: what problem this chapter solves,
  the key concepts and vocabulary needed before the examples make sense.
  (Students understand worked examples far better with the "why" up front.)
- Each worked **example** from the slides: embed the slide figure, give a
  detailed walkthrough, and add a callout linking to the exam questions it
  underpins (`🎯 考古題連結：…`).

Keep a stable numbering (範例1, 範例2, …) so the solutions doc can cite them.

---

## Quality bar (check before declaring done)

- No question reduced to a one-line "answer = X". Every one has a real worked
  solution a student could learn from.
- Every figure that exists in the source and aids understanding is embedded,
  not just described. Prefer the cleanest source (typed > scanned).
- `verify_guide.py images` reports 0 missing embeds.
- `verify_guide.py coverage --expect <all question IDs>` reports 0 missing.
- If slides were provided, every exam question maps to a lecture section in the
  coverage index — and if a recurring exam topic has **no** matching slide
  section, say so explicitly (don't fake a link); add the section from the
  slides if the content is actually there but you'd skipped it.
