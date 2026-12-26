# Task

Coordinate the notes for the textbook below, working on one chapter at a time (or the configured batch size) so I can check my quota before you continue.

- **Textbook Name** — An Introduction to Statistical Learning with Applications in Python (ISLP) - James, Witten, Hastie, Tibshirani, Taylor
- **Starting Chapter** — 1
- **Chapters per batch** — 1
- **Input directory** — /home/iusecookies64/Desktop/Tushar/notes/tempp/Statistical Learning/extracted
- **Output directory** — /home/iusecookies64/Desktop/Tushar/notes/content/Machine Learning/ISLP
- **Reporting style** — Terse (minimal progress pings; link finished notes and flag substantive issues only — no summaries)
- **Special Instructions** — None

1. Use the `contents/` images in the input directory to map each top-level section’s start and end pages (grouping subsections like `X.Y.1` under `X.Y`). Confirm the filename-to-printed-page offset on the chapter’s first page, and always inspect the `Problems` page since the last section often finishes above `Problems`. Save a short outline with draft numbers, full page ranges (including subsections), and the absolute input path in `tempp/<book-id>/ch<number>-work/outline.md`.
2. Assign one fresh-context subagent per top-level included section (no shared conversation history). Give each writer the **full chapter outline** and **absolute image paths**, but instruct them to read **only their assigned pages** unless a table, figure, or data item referenced in their section sits on another page (log any extra page opened and why). Give the chapter opener to the first writer.
3. Have every writer follow `AGENTS.md` for notes and active recall. Include all theory, proofs, worked examples, starred sections, and recaps; skip practice exercises. Use placeholders for textbook figures. Write all prose and example wording in original conversational phrasing (keeping formulas, data, tables, and formal definitions exact) to avoid verbatim copying. Flag obvious textbook typos or discrepancies briefly in a callout. **This is strictly a note-writing task — do not run or verify any code or scripts.**
4. Ask each writer to save two files in the work folder, numbered in reading order. For example, `01.md` starts with `# 3.1 Section Title` and the actual printed page range; `01.index.md` starts with `## 3.1 Section Title`. Leave dividers and `# Skeleton Index` to the merger.
5. Keep writer completion reports brief: file paths, actual printed page range, any extra pages opened and why, missing cross-page floats, and substantive errata only. Trust their reports — do not reread drafts or ask them to paste notes into chat. If interrupted, check which `XX.md`/`XX.index.md` pairs already exist and resume only unfinished sections from `outline.md`.

Once all sections are ready, run this from the repository root with the actual paths, section count, and a cross-platform-safe filename (e.g., use `-` instead of `:`):

```sh
python scripts/merge_chapter.py --work-dir "<work folder>" --sections <count> --output "<output directory>/03. Chapter Title.md"
```

After a successful merge, remove `outline.md` and the empty work folder, link me to the finished note(s), and flag any substantive issues. **Ask me before starting the next chapter, optional/starred chapter, or appendix.**
