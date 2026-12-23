# Task

I want you to coordinate the notes for the following textbook, starting with the chapter mentioned. Work on one chapter at a time so I can check my quota before you continue.

- **Textbook Name** — Introduction to Probability and Statistics for Engineers and Scientists (6e) - Sheldon M. Ross
- **Starting Chapter** — 1
- **Input directory** — /home/iusecookies64/Desktop/Tushar/notes/tempp/Statistics/extracted
- **Output directory** — /home/iusecookies64/Desktop/Tushar/notes/content/Mathematics/Introduction To Probability And Statistics
- **Special Instructions** — None

1. Use the `contents/` images in the input directory to find each section’s start and end pages. Save a short chapter outline with page ranges and draft numbers in `tempp/<book-id>/ch<number>-work/`.
2. Assign one subagent per included section with a fresh context (`fork_turns="none"`). Give each writer the full chapter outline for continuity, but have them read **only their assigned pages**. Give the chapter introduction to the first writer.
3. Have every writer follow `AGENTS.md` for notes and active recall. Include all theory, proofs, worked examples, starred sections and recaps. Skip practice exercises. Use placeholders for textbook figures and Python in place of R throughout.
4. Ask each writer to save two files in the work folder, numbered in reading order. For example, `01.md` starts with `# 3.1 Section title` and the printed page range. `01.index.md` starts with `## 3.1 Section title`. Leave the dividers and `# Skeleton Index` heading to the merger.
5. Trust the writers’ completion reports. Don’t reread their drafts or ask them to paste notes into chat. If interrupted, resume only unfinished sections using the saved outline.

Once all sections are ready, run this from the repository root with the actual paths and number of included sections.

```sh
python scripts/merge_chapter.py --work-dir "<work folder>" --sections <count> --output "<output directory>/03. Chapter Title.md"
```

After a successful merge, clean up the temporary outline, link me to the finished note and flag any issues. **Ask me before starting the next chapter or appendix.**
