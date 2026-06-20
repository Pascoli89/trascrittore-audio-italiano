#!/usr/bin/env python3
"""Trascrittore audio in italiano tramite OpenAI Whisper."""

import argparse
import sys
from pathlib import Path

import whisper


def transcribe(audio_path: Path, model_name: str) -> str:
    print(f"Caricamento modello '{model_name}'...")
    model = whisper.load_model(model_name)

    print(f"Trascrizione di '{audio_path}'...")
    result = model.transcribe(str(audio_path), language="it", verbose=False)

    return result["text"].strip()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Trascrivi un file audio in italiano."
    )
    parser.add_argument("audio", type=Path, help="File audio da trascrivere")
    parser.add_argument(
        "--model",
        default="small",
        choices=["tiny", "base", "small", "medium", "large"],
        help="Modello Whisper da usare (default: small)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="File di output (default: <nome_audio>.txt)",
    )
    parser.add_argument(
        "--print",
        dest="print_output",
        action="store_true",
        help="Stampa la trascrizione a schermo",
    )
    args = parser.parse_args()

    if not args.audio.exists():
        print(f"Errore: file '{args.audio}' non trovato.", file=sys.stderr)
        sys.exit(1)

    text = transcribe(args.audio, args.model)

    output_path = args.output or args.audio.with_suffix(".txt")
    if str(output_path) != "/dev/null":
        output_path.write_text(text, encoding="utf-8")
        print(f"Trascrizione salvata in '{output_path}'.")

    if args.print_output:
        print("\n--- Trascrizione ---")
        print(text)


if __name__ == "__main__":
    main()
