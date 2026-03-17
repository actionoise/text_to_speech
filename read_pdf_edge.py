"""
PDF to speech converter using Edge TTS.

This script extracts text from each page of a PDF file, cleans the text to
reduce unnatural pauses caused by line breaks and extra spaces, and generates
one MP3 audio file per page using Microsoft Edge Text-to-Speech voices.

"""



import asyncio
import re
import sys
from pathlib import Path

import edge_tts
from pypdf import PdfReader


VOICE_DEFAULT = "it-IT-ElsaNeural"
RATE_DEFAULT = "+0%"
VOLUME_DEFAULT = "+0%"


def clean_text(text: str) -> str:
    text = text.replace("-\n", "")         # Remove words split at the end of lines
    text = text.replace("\r", "\n")
    text = text.replace("\n", " ")         # Remove line breaks to avoid strange pauses
    text = re.sub(r"\s+", " ", text)       # Collapse multiple spaces
    return text.strip()


def extract_text_pages(pdf_path: str) -> list[str]:
    reader = PdfReader(pdf_path)
    pages = []

    for i, page in enumerate(reader.pages, start=1):
        try:
            text = page.extract_text() or ""
            text = clean_text(text)
            pages.append(text)
        except Exception as e:
            print(f"Error on page {i}: {e}")
            pages.append("")

    return pages


async def save_text_mp3(
    text: str,
    output_file: str,
    voice: str = VOICE_DEFAULT,
    rate: str = RATE_DEFAULT,
    volume: str = VOLUME_DEFAULT,
) -> None:
    communicate = edge_tts.Communicate(
        text=text,
        voice=voice,
        rate=rate,
        volume=volume,
    )
    await communicate.save(output_file)


async def create_audio_per_page(
    pdf_path: str,
    output_dir: str = "audio_pages",
    voice: str = VOICE_DEFAULT,
    rate: str = RATE_DEFAULT,
    volume: str = VOLUME_DEFAULT,
    min_chars: int = 15,
) -> None:
    pages = extract_text_pages(pdf_path)

    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    total = len(pages)
    print(f"Total pages found: {total}")
    print(f"Voice: {voice}")
    print(f"Speed: {rate}")
    print(f"Output folder: {out_dir.resolve()}")

    for i, text in enumerate(pages, start=1):
        if len(text.strip()) < min_chars:
            print(f"Page {i}: skipped (text too short or empty).")
            continue

        output_file = out_dir / f"page_{i:03d}.mp3"
        print(f"Creating audio for page {i}/{total}: {output_file.name}")

        try:
            await save_text_mp3(
                text=text,
                output_file=str(output_file),
                voice=voice,
                rate=rate,
                volume=volume,
            )
        except Exception as e:
            print(f"Error while creating audio for page {i}: {e}")

    print("Operation completed.")


def print_usage() -> None:
    print("Usage:")
    print("  python read_pdf_edge.py file.pdf")
    print("  python read_pdf_edge.py file.pdf voice rate")
    print("")
    print("Examples:")
    print("  python read_pdf_edge.py ecloud.pdf")
    print('  python read_pdf_edge.py ecloud.pdf it-IT-ElsaNeural "+10%"')
    print('  python read_pdf_edge.py ecloud.pdf it-IT-ElsaNeural "-15%"')


def main() -> None:
    if len(sys.argv) < 2:
        print_usage()
        sys.exit(1)

    pdf_path = sys.argv[1]

    if not Path(pdf_path).exists():
        print(f"File not found: {pdf_path}")
        sys.exit(1)

    voice = sys.argv[2] if len(sys.argv) >= 3 else VOICE_DEFAULT
    rate = sys.argv[3] if len(sys.argv) >= 4 else RATE_DEFAULT

    asyncio.run(
        create_audio_per_page(
            pdf_path=pdf_path,
            output_dir="audio_pages",
            voice=voice,
            rate=rate,
            volume=VOLUME_DEFAULT,
        )
    )


if __name__ == "__main__":
    main()