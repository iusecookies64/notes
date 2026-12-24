# General Agent Guidelines

This document defines the core operating principles, workspace boundaries, and scripting policies for AI agents.

## 1. Direct Execution & Scope Boundaries

- **Jump Straight to the Task:** Begin working on the user's explicit request immediately without unnecessary preamble or broad repository reconnaissance, unless the task inherently requires>
- **No Unsolicited Exploration:** Do **not** browse, list, search, or read files and directories that were not mentioned by the user or are not directly required to complete the task. Howeve>
- **Use Native Tools First:** Always use built-in agent tools (such as `read_file`, `edit_file`, `write_file`) for reading source documents, viewing PDFs/images, and writing or editing conte>

## 2. Scripting & Shell Execution Policy

Scripts and shell commands must **never** be used as a crutch for routine reading or post-hoc checking, but **should** be used when they prevent massive token waste on purely mechanical file>

### 2.1 Strictly Prohibited Scripting (Do NOT Do This)
1. **No Ad-Hoc Formatting Verification Scripts:**
   - Do **not** write or execute throwaway Python, regex, or shell scripts to verify Markdown structure, LaTeX delimiters, heading hierarchies, or callout formatting after writing or editing>
   - *(Note: Standard project build tools, compilers, linters, and test suites—such as `pytest`, `eslint`, `tsc`, `ruff`, or `cargo test` in software repositories—remain encouraged when veri>
2. **No File-Exploration or Document-Parsing Scripts:**
   - Do **not** run shell commands or Python scripts to explore the directory tree, inspect file lengths/contents, or extract text/images from PDFs when native reading tools can handle them >

### 2.2 High-Efficiency Mechanical Operations (When to Use or Propose Scripts)
1. **Bulk File Concatenation, Splicing, and Splitting:**
   - When a workflow requires purely mechanical manipulation of large text blocks—such as **concatenating multiple large files** (e.g., combining ~1,000-line sections written by subagents in>
   - In these high-leverage cases where a short script or shell command (`cat`, `sed`, `head`/`tail`, or a 5-line Python script) will save substantial time and token usage:
     - **Run the concise command/script directly** if it is a safe, deterministic mechanical step (like concatenating completed subagent section files into the final target file), **or ask t>
     - Clean up any temporary helper scripts or intermediate files immediately after the operation succeeds.

---

# Note Writing & Skeleton Index Guidelines

Follow these formatting and writing standards strictly when creating study notes or active-recall indexes, alongside `Agents/GeneralGuidelines.md`.

## 1. Note Writing Guidelines

### 1.1 Scope & Theoretical Rigor
- **Complete Coverage:** Cover all theory and in-text worked examples in the source material—every definition, theorem (with proof if present), corollary, remark, and worked example.
- **Source-Bound:** Only include concepts, definitions, theorems, proofs, and examples from the provided source. Do not import external facts unless asked, though conversational phrasing, motivating questions, and intuitive explanations are encouraged.
- **New Notes (Initial Generation):**
  - Include all theory, principles, and **in-text worked examples** from the source.
  - **Exclude** end-of-section practice problems and exercises unless asked otherwise.
  - Selected problems added later must be preserved and indexed.
- **Updating / Refactoring Existing Notes:**
  - **Preserve All Content:** Keep all existing theory, in-text examples, curated problems, and images. Never drop previously included examples or problems.
  - **Inspect Full Outline (No Isolated Writing):** When adding new content or updating existing sections, never read or write in isolation. Always inspect all headings and subheadings first using a simple shell command (e.g., `grep -E '^#{1,6} ' <file>`). This saves tokens, reveals what the note contains, prevents duplicate writing, and enables natural backward/forward references (only when genuinely necessary, never forced) so the note reads engagingly as if authored by a single entity rather than disconnected agents.
  - **Standardize Examples:** Wrap worked example prompts in `> [!example] Example: [Relevant Title]` callouts, with `**Solution:**` in regular text directly below (ending with `$\blacksquare$`).
  - **Standardize Problems:** Wrap curated exercise prompts in self-contained `> [!abstract] Problem Statement` callouts (expanding shared stems if needed), with `**Solution:**` in regular text below.
  - **Fix Formatting:** Repair skipped heading levels, legacy callout tags (e.g., `[!info] Definition` $\to$ `[!abstract] Definition: ...`, `[!abstract] Theorem` $\to$ `[!theorem] ...`), broken LaTeX delimiters, and misplaced subsections.
- **Sync Skeleton Index:** Always add or update the `# Skeleton Index` at the end of the file whenever notes are created or modified.

### 1.2 Writing Style: Theory & Examples vs. Problem Solutions
- **Theory & Worked Examples (Conversational Style):**
  - **Tutor-Like Voice:** Write theory sections (concepts, definitions, theorems, proofs, and intuition) and in-text worked example solutions in an engaging, 1-on-1 conversational style rather than dry, robotic, encyclopedia-style prose.
  - **Motivate & Unpack:**
    - Lead into definitions, theorems, and examples with motivating context or questions (e.g., *"Why do we need this condition?"*).
    - Unpack formal definitions, equations, theorems, and worked examples in plain language afterward, highlighting why the theory applies and what it demonstrates (e.g., *"In other words, this guarantees that..."*).
  - **Prose Over Bullet Dumps:** Default to connected paragraphs for explanations, intuition, and derivations. Reserve lists for discrete items (e.g., assumptions, cases, or component properties).
- **Problem Solutions (Direct & Concise — Rudin Style):**
  - When writing solutions to exercises or curated problems, drop the conversational filler and write in a **direct, concise, and mathematically rigorous style**—economical and self-contained, as if written by Walter Rudin.
  - State the argument or computation cleanly with zero unnecessary preamble, justifying every logical step tightly without handwaving.

### 1.3 LaTeX & Math Formatting
1. **Inline Math (`$...$`):**
   - Use for all variables, symbols, constants, signals, bounds, and parameters (e.g., `$x$`, `$V_{DD}$`, `$t_{pd}$`, `$\mathbb{R}^n$`).
   - Do not put spaces inside the `$` delimiters (`$formula$`, never `$ formula $`). Never write naked math symbols in plain text.
2. **Display Math (`$$`):**
   - Opening and closing `$$` **must always be on their own lines** (never `$$formula$$`):
   ```markdown
   $$
   f(x) = \int_1^x \frac{1}{t} \, dt
   $$
   ```
3. **Multi-Step Derivations:**
   - Use `\begin{aligned} ... \end{aligned}` (or `align`) inside display math with `&` alignment and `\\` line breaks:
   ```markdown
   $$
   \begin{aligned}
   F &= \overline{(A + B) \cdot (C + D)} \\
     &= \overline{A + B} + \overline{C + D}
   \end{aligned}
   $$
   ```
4. **Display Math in Lists:** Indent the `$$` block to match the list item's indentation:
   ```markdown
   1. **Setup Time Constraint:**
      $$
      T_{c} \ge t_{pcq} + t_{pd} + t_{setup} + t_{skew}
      $$
   ```
5. **Display Math in Callouts:** Prefix every line with `>`:
   ```markdown
   > [!abstract] Definition: One-to-One Function
   > $$
   > f(x_1) \neq f(x_2) \quad \text{whenever } x_1 \neq x_2
   > $$
   ```

### 1.4 Headings & Section Dividers
- **Strict Heading Hierarchy (Never Skip Levels):**
  - `# X.Y Section Title` (H1) — major top-level sections (including `# Chapter X Additional Exercises` and `# Skeleton Index`).
  - `## Topic Name` (H2) — main subtopics (including `## X.Y Exercises`).
  - `### Concept Name` (H3) — specific subsections, sub-concepts, or proofs.
  - **Problem Headings:** Always place problem headings one level directly below their parent container:
    - Under H1 (`# Chapter X Additional Exercises`) $\to$ `## Problem XY: Title` (or `## Additional Problems` $\to$ `### Problem XY: Title`).
    - Under H2 (`## X.Y Exercises`) $\to$ `### Problem XY: Title`.
    - Under H3 (`### [Category]`) $\to$ `#### Problem XY: Title`.
- **Section Separators (`---`):** Use `---` **only** between major top-level `#` (H1) sections. Never use `---` within a section.

### 1.5 Obsidian Callouts & Proofs
Use callouts as visual anchors for formal blocks while keeping surrounding explanations in regular prose:
- `> [!abstract] Definition: [Term]` — formal definitions and axioms.
- `> [!theorem] [Theorem / Law Name]` — theorems, laws, lemmas, and corollaries.
- `> [!example] Example: [Relevant Title]` — worked in-text examples.
- `> [!abstract] Problem Statement` — curated problem/exercise prompts.
- `> [!warning] [Caution / Pitfall]` — common misconceptions or cautions.
- `> [!summary] [Summary]` — section or concept summaries.
- `> [!note] [Theoretical Remark]` — key conceptual remarks, intuitions, and trade-offs.
- **Proofs & Solutions:** Place directly **below** the callout in regular text (not inside a callout), ending with `$\blacksquare$`. Start theorem proofs with `**Proof:**` (conversational style), worked example solutions with `**Solution:**` (conversational style), and curated problem solutions with `**Solution:**` (direct, concise, Rudin-like style).

### 1.6 Figures, Diagrams & Tables
- **Contextual Placement:** Place images (`![](image_0.png)`) immediately next to the concept they illustrate; never batch images at the end.
- **Diagram Placeholders:** If a source figure is referenced without an image file, insert:
  ```markdown
  > [!figure] Figure Placeholder: Figure X.Y - [Brief description]
  ```
- **Tables:** Format OCR tables, truth tables, and state tables into clean Markdown tables.

### 1.7 Source Correction
- Fix OCR artifacts, broken line wraps, and garbled symbols.
- Correct speech-to-text errors in transcripts into proper domain terminology (e.g., "sea moss" $\to$ "CMOS", "key map" $\to$ "K-map", "t p d" $\to$ `$t_{pd}$`).

### 1.8 File Naming (Cross-Platform Compatibility)
- Name all note files (and folders) so they are universally supported across Linux/Ubuntu, Windows, macOS, and Android file systems.
- **Forbidden Characters:** Never use `<`, `>`, `:`, `"`, `/`, `\`, `|`, `?`, `*`, or control characters in filenames. Use a hyphen (`-`) instead of a colon (`:`) for subtitles or separators.
- **Reserved Names & Boundaries:**
  - Avoid Windows reserved device names (`CON`, `PRN`, `AUX`, `NUL`, `COM1`–`COM9`, `LPT1`–`LPT9`), even with an extension.
  - Do not end a filename or folder name with a trailing space or period (`.`).
- **Case & Length:** Avoid relying on case sensitivity to distinguish two files (e.g., `Notes.md` vs. `notes.md`), and keep filenames reasonably short so full paths stay well within cross-platform limits.

## 2. Skeleton Index Guidelines

The **Skeleton Index** at the end of a note acts like a closed-book exam: testing exhaustive active recall of every concept, worked example, and problem without hints, formulas, or solutions.

### 2.1 Structure & Sequential Order
- **Strict 1:1 Chronological Order:** Mirror the exact top-to-bottom sequence of headings, subtopics, worked examples, and problems in the notes. Never pool items into artificial buckets (e.g., no separate "All Definitions" or "All Theorems" sections).
- **Formatting Hierarchy:**
  - Precede with `---` and `# Skeleton Index` (H1).
  - `## [Section Number & Title]` (H2) for main sections.
  - `### [Subsection Title]` (H3) for subsections.
  - `**[Topic Title]**` for specific topics.
  - Bullet points (`- ...`) for active-recall prompts.
- **Exhaustive Coverage & LaTeX:** Cover every definition, theorem, derivation, mechanism, trade-off, worked example, and curated problem, following all LaTeX rules from **Section 1.3**.

### 2.2 Zero Spoilers (Exam Conditions)
1. **No Formulas or Values in Theory Prompts:** State *what* to recall or derive, never the formula, bound, or value itself (e.g., *"Derive the expression for [Metric]"* or *"State the bounds on [Parameter]"*).
2. **No Proof Hints:** Never reveal proof techniques, substitutions, or identities (e.g., *"Prove [Theorem] analytically and conceptually"*).
3. **No Leaked Conclusions:** Do not spoil outcomes in prompts (e.g., *"Analyze the effect of [X] on [Y]"* instead of *"Explain why [X] increases [Y]"*).
4. **No Solutions:** Exclude all answers, hints, parenthetical cues, and intermediate steps.

### 2.3 Worked Examples & Curated Problems (Full Statements)
- Include every in-text worked example and curated problem from the notes with its **complete, self-contained statement** (all premises, initial conditions, data, and questions to solve/prove).
- The reader should never have to memorize the question itself—only how to solve it. Exclude all hints, steps, and final answers.

### 2.4 Actionable Prompt Verbs
Phrase theoretical prompts as direct challenges using strong imperative verbs:
- *"Define..."*, *"State the necessary conditions for..."*, *"State and prove [Theorem]"*, *"Derive the governing equation for..."*, *"Explain the mechanism behind..."*, *"Compare [X] vs [Y] in terms of [Criteria]"*, *"Determine..."*, *"Evaluate and justify..."*.


---

# Visualization Guidelines

This document defines the environment, libraries, styling standards, workspace structure, and workflows for generating mathematical and technical visualizations (static figures and animations) across the repository.

## 1. Environment & Available Libraries

All visualization scripts must run inside the dedicated **`visuals`** Conda environment (Python 3.11):
- Run commands via `conda run -n visuals <command>` or after activating the environment via `conda activate visuals`.

### Available Libraries and Tools:
- **Manim Community (`manim`)**: Programmatic 2D/3D mathematical animations and static scene frames (`manim -s`).
- **Matplotlib (`matplotlib`)**: 2D and 3D plotting, coordinate geometry, custom patches, and publication-quality figures.
- **Pillow (`PIL`)**: Raster image processing, transformations, and format conversion.
- **NumPy & SciPy**: Vector/matrix computations, coordinate projection, numerical calculus, and scientific algorithms.
- **SymPy**: Symbolic mathematics, algebraic derivations, and exact formula manipulation.
- **Seaborn**: Statistical data visualizations and styled distribution plots.
- **Plotly**: Modern interactive and high-resolution charting.
- **NetworkX**: Graph theory structures, network nodes, and tree visualizations.
- **LaTeX (pdfTeX / TeX Live with `amsmath`, `amssymb`)**: Native typesetting for LaTeX mathematical typography.
- **ffmpeg**: Video compilation, slicing, re-encoding, and audio/video format conversions.

## 2. Workspace & Directory Rules

- Put all visualization projects inside **`tempp/Visualization/`**.
- For each visualization task, create a dedicated folder inside `tempp/Visualization/` (e.g., `tempp/Visualization/<task_name>/`).
- Place **all** script files, intermediate build/media files (e.g., `./media`), and final exported outputs inside this dedicated task folder.
- Execute all generation scripts from inside that dedicated folder (or pass `--media_dir ./media`) so that **nothing is generated outside this folder**.

## 3. Universal Theme & Verification Rules

- **Dark Theme:**
  - Set the background color to `#121212` (for Manim: `config.background_color = "#121212"`; for Matplotlib: `facecolor="#121212"` on both figure and axes).
  - Use light, high-contrast, vivid colors for all axes, grids, geometry, text, and labels (e.g., Cyan `#38BDF8`, Salmon/Coral `#F87171`, Gold `#FACC15`, Violet `#C084FC`, Teal `#2DD4BF`, Crisp White `#FFFFFF`, Slate Gray `#94A3B8`).
- **Clutter-Free Visuals:**
  - Prioritize visual geometry, intuitive arrows, and concise mathematical notations over large blocks of text.
  - Avoid lengthy paragraphs, explanations, or cards inside the diagram itself unless explicitly requested.
- **Visually inspect every exported figure and animation before delivery.** Fix, re-render, and recheck until the result is accurate, readable, and free of visible defects.
- **Subagents for Multiple Visuals:**
  - When generating multiple diagrams or complex visual suites, delegate separate visuals to subagents where each subagent strictly adheres to these guidelines.

## 4. Format-Specific Instructions

### 4.1 Static Figures (Matplotlib or Manim Static `-s`)
- **Format:** Export or convert the final figure into a storage-efficient **`.webp`** file.
- **Export Methods:**
  - **Matplotlib / Pillow:**
    ```python
    fig.savefig("output.webp", format="webp", dpi=150, pil_kwargs={"quality": 85}, bbox_inches="tight")
    ```
  - **CLI Tools:**
    ```bash
    cwebp -q 85 input.png -o output.webp
    # or
    ffmpeg -i input.png -c:v libwebp -quality 85 output.webp
    ```
- **Workflow:**
  1. Write the figure generation script inside `tempp/Visualization/<task_name>/`.
  2. Execute the script in the `visuals` environment and resolve any runtime/LaTeX errors.
  3. Ensure the final image is saved as `.webp` inside the dedicated folder.

### 4.2 Animations (Manim Community / Video)
- **Format:** Export or convert the final animation into a storage-efficient **`.webm`** file (VP9 codec).
- **Resolution & Framerate:** Render at **720p** resolution (`1280x720`, 30 fps — e.g., `manim -qm` or `-r 1280,720 --fps 30`).
- **Conversion Command:**
  ```bash
  ffmpeg -i input.mp4 -c:v libvpx-vp9 -b:v 0 -crf 36 -an output.webm
  ```
- **Workflow:**
  1. Write the Manim script inside `tempp/Visualization/<task_name>/`.
  2. Compile the script to video with `--media_dir ./media` (to ensure intermediate files stay local) and resolve any syntax or runtime errors.
  3. Convert the rendered `.mp4` into a `.webm` file inside the dedicated folder.

## 5. Integrating Visualizations into Notes

After generating and visually verifying a visualization, integrate it directly into the target note rather than leaving it only inside `tempp/Visualization/`:

- **Asset Placement (Same Folder as the Note):** Copy the final `.webp` or `.webm` file into the **exact same folder** as the target note (right next to the `.md` file). Keep scripts and intermediate build artifacts inside `tempp/Visualization/<task_name>/`.
- **Contextual Placement (No Cold Drops):** Insert the visualization immediately next to the concept, derivation, theorem, or example it illustrates—never batched at the end of a section or note. Introduce or reference it naturally in the surrounding prose so it never appears as an unacknowledged cold drop.
- **Standard Visualization Callout:** Wrap the embedded media and a brief explanation inside a `> [!figure]` callout (matching the `[!figure]` convention in Note Writing Section 1.6). Briefly explain what the visual shows and highlight the key takeaway or feature the reader should notice.
- **Required Embed Formats:**
  - **Static Images (`.webp`):** Use Obsidian wiki-link embed syntax with the filename only (e.g., `![[05. Applications Of Integration-1793674074907.webp]]`):
    ```markdown
    > [!figure] Visualization: [Concise Title]
    > ![[05. Applications Of Integration-1793674074907.webp]]
    > Brief explanation of what the figure illustrates and the key intuition or relationship to notice.
    ```
  - **Animations / Videos (`.webm`):** Use an HTML `<video>` tag with `autoplay loop muted playsinline` and the filename only (e.g., `<video src="fig_1_2_parse_tree_eval.webm" autoplay loop muted playsinline></video>`):
    ```markdown
    > [!figure] Visualization: [Concise Title]
    > <video src="fig_1_2_parse_tree_eval.webm" autoplay loop muted playsinline></video>
    > Brief explanation of what the animation demonstrates and what progression to watch as it loops.
    ```
