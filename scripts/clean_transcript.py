#!/usr/bin/env python3
"""
clean_transcript.py

Takes a WebVTT (.vtt) or SRT transcript/subtitle file and outputs a clean transcript:
- Removes timestamps, cue numbers, and WebVTT metadata.
- Cleans HTML/voice tags (<v>, <b>, <i>, <c>, etc.) and unescapes HTML entities.
- Combines consecutive sentences/lines by the same person into a single continuous speech block.
- Handles multi-speaker, single-speaker, and non-labeled transcripts.
- Optionally deduplicates consecutive identical lines or sentences.
"""

import argparse
import html
import re
import sys
from pathlib import Path


def clean_vtt(vtt_text: str, deduplicate_consecutive: bool = True) -> str:
    """
    Cleans raw WebVTT / SRT text and merges consecutive sentences by the same speaker.
    
    Args:
        vtt_text: Raw string content of the VTT file.
        deduplicate_consecutive: If True, skips immediate duplicate text chunks.
        
    Returns:
        Cleaned, merged transcript string.
    """
    # Normalize line breaks
    vtt_text = vtt_text.replace("\r\n", "\n").replace("\r", "\n")

    # Split into cue blocks separated by one or more blank lines
    raw_blocks = re.split(r"\n\s*\n+", vtt_text.strip())

    speaker_turns = []  # List of [speaker_name_or_None, [text_segments]]
    has_any_speaker = False

    for block in raw_blocks:
        lines = [line.strip() for line in block.split("\n") if line.strip()]
        if not lines:
            continue

        # Skip WebVTT header or note blocks without timestamps
        if lines[0].startswith(("WEBVTT", "NOTE", "STYLE", "REGION")) and not any("-->" in l for l in lines):
            continue

        # Locate the timestamp line (e.g. 00:00:02.420 --> 00:00:11.560)
        ts_idx = -1
        for idx, line in enumerate(lines):
            if "-->" in line:
                ts_idx = idx
                break

        if ts_idx == -1:
            continue

        # Everything after the timestamp line is dialogue text
        cue_text_lines = lines[ts_idx + 1:]
        cue_text = " ".join(cue_text_lines).strip()
        if not cue_text:
            continue

        # Unescape HTML entities (e.g., &amp; -> &, &nbsp; -> space)
        cue_text = html.unescape(cue_text)

        # Detect WebVTT voice tags: <v Speaker Name>Text</v>
        speaker = None
        v_match = re.match(r"^<v(?:\.[^>]+)?\s+([^>]+)>(.*?)(?:</v>)?$", cue_text, flags=re.DOTALL)
        if v_match:
            speaker = v_match.group(1).strip()
            cue_text = v_match.group(2).strip()

        # Remove remaining HTML / formatting tags (e.g. <b>, <i>, <c.color>)
        cue_text = re.sub(r"<[^>]+>", "", cue_text).strip()

        # Detect "Speaker Name: Text" pattern
        # Avoid matching URLs or pure timestamps/numbers
        colon_match = re.match(r"^([A-Za-z0-9 _.\'-]{1,50}?):\s*(.*)$", cue_text)
        if colon_match:
            prefix = colon_match.group(1).strip()
            # Ensure it is not a protocol (http/https) and not numeric
            if prefix.lower() not in ("http", "https") and not prefix.isdigit():
                speaker = prefix
                cue_text = colon_match.group(2).strip()

        if speaker:
            has_any_speaker = True

        # Normalize inner whitespace
        cue_text = re.sub(r"\s+", " ", cue_text)
        if not cue_text:
            continue

        # Determine how to append or group the speech
        if speaker_turns:
            prev_speaker = speaker_turns[-1][0]
            # Same speaker or speaker continues without a new speaker tag
            if speaker is None or speaker == prev_speaker:
                prev_segments = speaker_turns[-1][1]
                # Avoid exact duplicate consecutive cues if flag is enabled
                if deduplicate_consecutive and prev_segments and prev_segments[-1] == cue_text:
                    continue
                prev_segments.append(cue_text)
                continue

        # Different speaker or first speaker
        speaker_turns.append([speaker, [cue_text]])

    # Build final output paragraphs
    output_paragraphs = []
    for spk, segments in speaker_turns:
        combined_text = " ".join(segments).strip()
        if spk and has_any_speaker:
            output_paragraphs.append(f"{spk}: {combined_text}")
        else:
            output_paragraphs.append(combined_text)

    return "\n\n".join(output_paragraphs)


def clean_vtt_file(input_path: Path, output_path: Path, deduplicate_consecutive: bool = True) -> str:
    """
    Reads an input VTT file, cleans it, and optionally writes to output_path.
    
    Args:
        input_path: Path to the .vtt or .srt file.
        output_path: Optional path to save the cleaned transcript.
        deduplicate_consecutive: If True, drops identical consecutive cue repetitions.
        
    Returns:
        Cleaned transcript string.
    """
    input_path = Path(input_path)
    with open(input_path, "r", encoding="utf-8", errors="replace") as f:
        content = f.read()

    cleaned = clean_vtt(content, deduplicate_consecutive=deduplicate_consecutive)

    if output_path is not None:
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(cleaned)

    return cleaned


def main():
    parser = argparse.ArgumentParser(
        description="Clean a WebVTT (.vtt), SRT (.srt), or transcript file by removing timestamps/tags and merging consecutive speaker lines."
    )
    parser.add_argument(
        "input_path",
        type=Path,
        help="Path to the input transcript file.",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Optional path for the cleaned output file (defaults to <input_stem>_clean.txt in the same directory).",
    )
    parser.add_argument(
        "--no-dedup",
        action="store_true",
        help="Keep identical consecutive cues instead of deduplicating them.",
    )
    args = parser.parse_args()

    input_path = args.input_path
    if not input_path.is_file():
        print(f"Error: File not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    output_path = args.output or input_path.with_name(f"{input_path.stem}_clean.txt")
    cleaned = clean_vtt_file(
        input_path,
        output_path=output_path,
        deduplicate_consecutive=not args.no_dedup,
    )
    print(f"Clean transcript successfully written to: {output_path}")
    print(f"Total characters: {len(cleaned)}")


if __name__ == "__main__":
    main()
