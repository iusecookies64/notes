# Task

Coordinate the notes for the textbook below, working on one chapter at a time (or the configured batch size) so I can check my quota before you continue.

- **Textbook Name** — Linear Models in Statistics (2e) - Alvin C. Rencher, G. Bruce Schaalje
- **Starting Chapter** — 1
- **Chapters per batch** — 1
- **Input directory** — /home/iusecookies64/Desktop/Tushar/notes/tempp/Linear Models In Statistics/extracted
- **Output directory** — /home/iusecookies64/Desktop/Tushar/notes/content/Mathematics/Probability And Statistics/Linear Models In Statistics
- **Reporting style** — Terse (minimal progress pings; link finished notes and flag substantive issues only — no summaries)
- **Special Instructions** — Any R code must be converted to python

1. Use the `contents/` images in the input directory to map each top-level section’s start and end pages (grouping subsections like `X.Y.1` under `X.Y`). Write an outline file essentially replicating the contents information that you read in the images. Also in that file mention input directory, image structure, and the guidelines file `AGENTS.md` and generic chapter/section agnostic description for the task at hand which is as follows,
    - The subagent (writer) get's assigned chapter and section in it. The writer should find page number for it's relevant section and then open the images starting that page and keep opening next page until the section ends. And it may open other pages if required to reference any previous diagram/table or something else which is used in current section (but this it should do only when absolutely necessary).
    - Once it has read through the content, then it should start with writing the notes for that section, it should create save two files, one containing the notes and other containing the skeleton index. The files should be named as follows,
        1. The notes file names as section number e.g. `XY.md`.
        2. The index file should be named as `XY.index.md`.
This way to each new subagent you can used this common instruction file and just provide the assigned chapter and section (token efficiency).
2. You Don't have to open textbook pages yourself, there is no offset in textbook page number and images name, they are completely in sync.
3. Once a chapter is finished (all writers finished), you don't have to manually check their work, trust their reports.
4. If interrupted, check which `XX.md`/`XX.index.md` pairs already exist and resume only unfinished sections.

Once all sections are ready, run this from the repository root with the actual paths, section count, and a cross-platform-safe filename (e.g., use `-` instead of `:`):

```sh
python scripts/merge_chapter.py --work-dir "<work folder>" --sections <count> --output "<output directory>/03. Chapter Title.md"
```

After a successful merge, link me to the finished note(s), and flag any substantive issues. Don't give me summaries of the work, only form that it is done. **Ask me before starting the next chapter, optional/starred chapter, or appendix.**