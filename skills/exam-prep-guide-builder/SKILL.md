---
name: exam-prep-guide-builder
description: >-
  Use this skill when a user points you at past test/exam PDFs of ANY kind —
  quizzes, midterms, finals, certification, licensing, entrance, or standardized
  tests (考古題, 歷屆試題, 小考, 模擬考, 證照考, 國考) — often a folder of several
  papers, sometimes with answer keys or course material, and wants them turned
  into study material: organizing the questions by topic, ranking which topics
  recur most, writing detailed step-by-step solutions, extracting the figures
  from the PDFs, marking answer-key vs. derived answers, or linking each question
  to the relevant course section. Phrasings like "整理考古題", "幫我準備考試",
  "把考古題整理成複習講義", "make a study guide from these exams", "solve all the past
  papers", "which topics show up most". Prefer it over plain ad-hoc PDF reading
  when the goal is exam prep across multiple papers. Do NOT use for: a single PDF
  read, extracting text from one file, merging/splitting PDFs, generating
  brand-new practice questions, study advice when no files are given, plotting
  scores, or a cheat sheet from personal notes.
---

# Exam-prep guide builder

## What this produces

A study guide (one or several `.md` files) that a student can revise from:
questions grouped by **recurring topic**, each topic showing its **frequency
across years**, a **detailed worked solution** (never a one-line answer), the
**actual figures lifted from the PDFs**, and — when lecture slides are provided —
a **cross-reference** from every exam question to the lecture section that
teaches the concept. See `references/guide_structure.md` for exact templates.

## The core insight that makes this fast

Exam folders are big (hundreds of pages once you add slides). Rendering every
page as an image to "read" it is the slow, expensive trap. **Text first, images
only for figures.** Extract text to find *where* the questions, solutions, and
diagrams are; then read images only for the pages that actually have figures or
handwriting. The bundled scripts exist so you don't re-derive this each time.

## Workflow

### 1. Discover and classify the material
Run `python scripts/pdf_scan.py list <folder>` to see every PDF and its page
count. Then classify each file by name and a glance at its text:
- **exam question papers** (the problems)
- **answer keys / solutions** (typed or handwritten/scanned — pair them with
  their question paper by year)
- **lecture slides** (optional; used for the concept cross-reference)

Note which are *typed* (clean, embedded figures) vs *scanned/photographed*
(one image per page) — it changes how you extract figures in step 4.

### 2. Locate the content worth reading
For each PDF, `python scripts/pdf_scan.py locate <pdf>` lists the pages whose
text matches question/example cues. For full text of specific pages,
`python scripts/pdf_scan.py text <pdf> --pages 1,3,5-8`. Use the extracted text
as your primary source for problem statements and solutions — it's far cheaper
than reading images, and accurate for typed papers.

Read pages **as images** (the Read tool) only when you must: scanned/handwritten
solutions, or a page whose figure/table you need to transcribe precisely.

### 3. Build the topic map and frequency count
Across all exams, cluster the questions into recurring **types** (e.g. "loop
scheduling", "cache coherence", "branch prediction"). For each, record which
(year, question-number) it appears in. This (year,Qn)→topic mapping is the
backbone of the guide: it drives the frequency ranking and the final coverage
index. A tiny throwaway script or a table is fine for the counting.

### 4. Extract the figures
Make an `images/` folder beside where the guide will live. Use
`scripts/pdf_figures.py`:
- **typed papers/slides** → `embedded <pdf> --out images/ [--tag NAME]` pulls
  clean figures. Review the output and **read the PNGs** — embedded mode also
  yields text blocks; keep only the real diagrams.
- **scanned pages** → `render <pdf> --pages N --out images/` for whole pages, or
  `crop <pdf> --page N --rect x0,y0,x1,y1 --out images/fig.png` to lift one
  diagram out of a page (rect values are fractions 0..1; raise `--scale` for
  legibility).
Prefer the cleanest available source for any given diagram (a typed reprint
beats a blurry scan of the same figure). Delete extracted images you don't end
up embedding so the folder stays clean.

### 5. Write the guide
Follow `references/guide_structure.md`. Non-negotiables that define quality:
- **Detailed solutions.** Every question gets a real worked solution — formula,
  substitution, arithmetic, and the *why*. A reader should learn the method. No
  question may be left as a bare "answer = X".
- **圖文並茂.** Embed the source figures where they aid understanding, with a
  short "how to read this" note, rather than describing them in prose.
- **Frequency up front.** Lead with the topic frequency ranking.
- **Mark derived vs given answers.** Distinguish answers from an official key
  vs answers you worked out yourself (see the convention in the reference).
  Never present a derived answer as if it were official.
- **Coverage index at the end.** A table mapping every individual exam question
  to its topic (and lecture section, if slides given).

Let the volume decide one file vs several (see the reference).

### 6. Cross-reference to lecture sections (when slides provided)
For each recurring exam topic, find the lecture slide that teaches it (use
`pdf_scan.py locate`/`text` on the decks) and link to it. **Verify this honestly:
every exam question should land on a real lecture section.** If a recurring exam
topic seems to have no slide coverage, check again — the content may be on a deck
you labeled "no examples". If it genuinely isn't in the slides (e.g. a
textbook-only exercise), say so explicitly rather than inventing a link.

### 7. Verify before declaring done
- `python scripts/verify_guide.py images <guide.md>` → 0 missing embeds.
- `python scripts/verify_guide.py coverage <guide.md> --expect "<all question
  IDs>"` → 0 missing, using the IDs from your coverage index.
- If you split into multiple files, `verify_guide.py links` checks the
  cross-links between them resolve.
Fix anything that fails. These checks catch the two silent killers: broken
figure embeds and dropped questions.

## Dependencies
The scripts need PyMuPDF (`pip install pymupdf`). If a PDF is an image-only scan
with no text layer, `locate`/`text` return little — fall back to reading those
pages as images and extracting figures with `render`/`crop`.

## Tone and scope
This is a learning artifact. Optimize for a student trying to understand and
revise: clear explanations, honest provenance on answers, and figures that
replace walls of text. Breadth (every question covered) and depth (every
solution worked) both matter — don't trade one for the other.
