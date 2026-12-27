### Generate Theory Notes Prompt

We are in the process of developing notes for the book Calculus And Analytic Geometry (9ed). For this task you have to create notes for below mentioned sections and add them to the note @content/Mathematics/Calculus And Analytic Geometry (9e)/08. Infinite Series.md,

If single section provided, then you can finish the job yourself. In case of multiple sections provided, you don't have to read the content yourself, you have to spin up subagents for each section, each reads content for their own section, then created 2 files, one for note, and other for skeleton index, then you have to write a simple script that combines all in the right order.

The section(s) are extracted as images and are present in the following page ranges in the directory @tempp/Calculus/extracted (format page-XYZ.png)
- 8.1 -> 613 to 619

---

# Generate Textbook Notes

Coordinate the notes for the textbook below, working on one chapter at a time (or the configured batch size) so I can check my quota before you continue.

- **Textbook Name** — Statistical Inference (2e) - George Casella, Roger L. Berger.pdf
- **Starting Chapter** — 1
- **Chapters per batch** — 1
- **Input directory** — /home/iusecookies64/Desktop/Tushar/notes/tempp/Statistical Inference/extracted
- **Output directory** — /home/iusecookies64/Desktop/Tushar/notes/content/Mathematics/Probability And Statistics/Stastical Inference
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

---

### Generate Problem Solutions Prompt

We are in the process of developing notes for the book Calculus And Analytic Geometry (9ed).

I asked you previously to add notes for section 8.4 to the file @content/Mathematics/Calculus And Analytic Geometry (9e)/08. Infinite Series.md, which you did successfully, now I want to include some selected problems from the problem set of this section, and add them at the end of note for the section. Unlike the conversation style used for theory, I want more direct and concise solutions, like written by walter rudin himself.

The Problem Numbers Are:
23,33,34,35,36,37,39,41,42

The problem set pages are extracted as images and are present in the following page ranges in the directory @tempp/Calculus/extracted (format page-XYZ.png) from page 643 to 644.

For any out of text visualizations that are required, generate them, but not add them to the note yet, leave placeholder in the note, I'll review and add them myself.

---

### Generate MSC Notes Prompt (Old)

So, I am in the process of generating notes for my course subjects. We will generate full notes for every module for every subject one by one. I have not gone through the lectures, but have collected the list of topics for every lesson in each module (week) in a json file. Along with the list of topics, I have also included transcripts of the the lecture that sort of goes over the weeks topics (not exhaustive coverage). This is MSc curriculum, hence you have to keep the depth accordingly, you have to go through the topics and transcript for the week and then first generate a plan of what all topics and subtopics should be covered in the note, what to be taught in every subtopic etc. then once the plan is approved, you will launch subagents that each will be responsible for writing a particular section. Each subagent should generate 2 files, one for content, one for skeleton index, and you will use a simple script to combine the file in the correct order and put in output file. The agents should write the note following the guidelines.

#### Source Materials In:
@tempp/Trimester IV/Deep Learning

#### Output File:
@content/MSC DSAI/Trimester 4/Week 1 - Deep Learning Foundations.md

#### Annotated JSON Blueprint:
```json
{
    "Modules": [
    {
        "Title": "<string: Week Module Title (e.g. 'Week 1: Deep Learning Foundations')>",
        "Modules": [
        {
            "Title": "<string: Lesson Submodule Title (e.g. 'Lesson 1: Foundations of Deep Learning')>",
            "Modules": [
            /* Recursive submodules if present (typically empty: []) */
            ],
            "Topics": [
            {
                "Title": "<string: Topic / Content Item Title (e.g. 'Deep Learning vs Traditional ML')>"
            }
            ]
        }
        ],
        "Topics": [
        /* Direct week-level topics (e.g., Week Overview, Live Sessions, Lecture Recordings) */
        {
            "Title": "<string: Topic Title (e.g. 'Week 1: Overview')>"
        }
        ]
    }
    ]
}
```

#### Key Specifications 

Field Path                             │ Type                                   │ Description
────────────────────────────────────────┼────────────────────────────────────────┼─────────────────────────────────────────────────────────────────────────────────────────
Modules                                │ Array<Module>                          │ Top-level list containing only weekly modules (Week 0 to Week 13).
Module.Title                           │ string                                 │ Display name of the week or lesson.
Module.Modules                         │ Array<Module>                          │ Child submodules (e.g., lessons within a week). Follows identical recursive schema.
Module.Topics                          │ Array<Topic>                           │ Content items directly belonging to this module level, ordered as displayed on the LMS.
Topic.Title                            │ string                                 │ Display title of the topic/content item (videos, readings, practice quizzes, etc.).

---

### Generate MSC Notes Prompt (New)

I want you to do the following task,

1. First organize the material for my course present in the directory @tempp/Trimester IV/Financial Risk Analytics similar to the ones in @tempp/Trimester IV/Deep Learning, i.e. week wise, and inside every week the experiential learning/lab material has separate folder.

2. Once the course material is organized, we need to process them and clean them. Each week has three types of material, one is the regular lecture transcript, next is the week review lecture transcript and finally experiential learning.
    - If anything is in a zip file, then unzip it.
    - If anything is in pdf format, then extract the text in it using the script @scripts/simple_pdf_to_text.py
    - The Review lecture transcripts usually have unwanted text which can be cleaned using the script @scripts/clean_transcript.py
    - Use --help with both above scripts to know how to use them.
    - Remove old files once processed.

3. Once the course material is organized and cleaned, we need to synthesize each weeks material into notes. For it you can spawn subagents for each week that go through each weeks material and make notes according to the guidelines. The output notes must go in @content/MSC DSAI/Trimester 4/Financial Risk Analytics with note names in the format Week X - Title.md

---

### Generate MSC Assignment Prompt

Help me finish my assignment, the requirements will be provided to you, you have to go through them, any other required file/material will also be provided. You have to finish the assignment only using the course material (which will also be provided to you). Follow the following guidelines.

- The assignment should not look too professional or written by an AI, rather it should reflect how a college student (newbie) might do it.

- It must pass all plagiarism tests, hence you must use creativity (if there is scope) and avoid going for the established optimal solution.

- Use simple engligh language, it must be straight forward.

- If the deliverables contain a jupyter notebook, then write a python file that can be converted to notebook using jupytext. Before each cell explain what we are going to do, then once the file is run, add observation after each code cell based on the output.

- If the deliverables require a pdf, then writeout the content in markdown with all the attachments, I'll convert it to pdf.

Assignment Requirements And Files: @tempp/Trimester IV/Deep Learning/Assignment/extracted

Source Notes: @content/MSC DSAI/Trimester 4/Deep Learning

Output Files: @tempp/Trimester IV/Deep Learning/Assignment/solution

Environment: Use conda env called "ml" it should have everything, if not, then ask me, I'll install it for you.

---

### Re-Write Note(s) For A Beginner

Rewrite the study note(s) below so that someone **new to this domain** can read and learn from them effortlessly—without ever hitting unexplained jargon or abrupt topic jumps.

- **Target:** content/MSC DSAI/Trimester 4/Deep Learning
- **Reader Background:** Analytically strong (MSc DSAI), but new to the subject's domain terminology

## What I Want

1. **Read Like One Continuous Story:**
   - The entire note must flow as a single connected narrative where every section, concept, and formula builds naturally on the previous one and motivates what comes next.
   - Open with a brief framing of the note's overall arc, add smooth bridges between sections, and maintain continuity across weeks/chapters when rewriting a folder of notes.

2. **Explain Every Term Inline Through Its Mechanism:**
   - Unpack every domain, technical, or specialized term right where it first appears—woven into connected, tutor-like prose rather than pausing for pre-table vocabulary lists or glossary dumps.
   - Go beyond dictionary synonyms: explain *what it is, why it exists, and how it actually works* (using short, concrete mini-examples whenever a mechanism would otherwise feel abstract).
   - Translate every variable, numerator, denominator, and parameter in formulas into plain English, and flag overloaded terms whose meaning shifts across contexts.

3. **Preserve 100% of Original Content & Follow Repo Standards:**
   - Keep all existing theory, formulas, tables, images/figures, worked examples, curated problems, and lecture-specific caveats intact—stay strictly source-bound without inventing external syllabus topics.
   - Follow `.agents/AGENTS.md` for Markdown structure, Obsidian callouts, LaTeX formatting, and scripting rules, and update `# Skeleton Index` in strict 1:1 chronological order with zero spoilers.

## Execution

- If **Target** is a single note, read it completely first and rewrite it section by section so nothing is rushed or truncated.
- If **Target** is a folder of notes, inspect the file list and top-level headings first for cross-note continuity, then spawn parallel subagents (one note per subagent, each rewriting section by section) so all notes follow the same standard.