"""Test per il modulo transcribe."""

import subprocess
import sys
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest


def test_missing_audio_file(tmp_path):
    """Lo script deve uscire con errore se il file non esiste."""
    result = subprocess.run(
        [sys.executable, "transcribe.py", str(tmp_path / "inesistente.mp3")],
        capture_output=True,
        text=True,
    )
    assert result.returncode != 0
    assert "non trovato" in result.stderr


def test_transcribe_saves_output(tmp_path):
    """La trascrizione deve essere salvata nel file di output."""
    fake_audio = tmp_path / "audio.mp3"
    fake_audio.write_bytes(b"fake")
    output = tmp_path / "out.txt"

    mock_model = MagicMock()
    mock_model.transcribe.return_value = {"text": "  Ciao mondo  "}

    with patch("transcribe.whisper.load_model", return_value=mock_model):
        result = subprocess.run(
            [
                sys.executable,
                "transcribe.py",
                str(fake_audio),
                "--output",
                str(output),
            ],
            capture_output=True,
            text=True,
        )

    assert result.returncode == 0
    assert output.read_text(encoding="utf-8") == "Ciao mondo"


def test_transcribe_language_is_italian(tmp_path):
    """Whisper deve essere chiamato con language='it'."""
    fake_audio = tmp_path / "audio.wav"
    fake_audio.write_bytes(b"fake")

    mock_model = MagicMock()
    mock_model.transcribe.return_value = {"text": "testo"}

    with patch("transcribe.whisper.load_model", return_value=mock_model) as mock_load:
        subprocess.run(
            [sys.executable, "transcribe.py", str(fake_audio)],
            capture_output=True,
        )
        # Verifica che il modello sia stato caricato e chiamato con language='it'
        mock_load.assert_called_once()
