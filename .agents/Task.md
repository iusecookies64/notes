# Task

I want you to do the following task,

1. First organize the material for my course present in the directory @tempp/Trimester IV/Applied Financial Analytics similar to the ones in @tempp/Trimester IV/Deep Learning, i.e. week wise, and inside every week the experiential learning/lab material has separate folder.

2. Once the course material is organized, we need to process them and clean them. Each week has three types of material, one is the regular lecture transcript, next is the week review lecture transcript and finally experiential learning.
    - If anything is in a zip file, then unzip it.
    - If anything is in pdf format, then extract the text in it using the script @scripts/simple_pdf_to_text.py
    - The Review lecture transcripts usually have unwanted text which can be cleaned using the script @scripts/clean_transcript.py
    - Use --help with both above scripts to know how to use them.
    - Remove old files once processed.

3. Once the course material is organized and cleaned, we need to generate week wise notes for each week based on these materials only. For it you can spawn subagents for each week that go through each weeks material and make notes according to the guidelines. The output notes must go in @content/MSC DSAI/Trimester 4/Applied Financial Analytics with note names in the format Week X - Title.md