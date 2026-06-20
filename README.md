# 🎙️ Trascrittore Audio Italiano

Strumento da riga di comando per trascrivere file audio in italiano usando [OpenAI Whisper](https://github.com/openai/whisper) in locale.

## Requisiti

- Python 3.8+
- [ffmpeg](https://ffmpeg.org/) installato nel sistema

## Installazione

```bash
pip install -r requirements.txt
```

## Utilizzo

```bash
python transcribe.py audio.mp3
```

Salva la trascrizione in un file `.txt` con lo stesso nome del file audio.

### Opzioni

| Flag | Descrizione | Default |
|------|-------------|---------|
| `--model` | Modello Whisper (`tiny`, `base`, `small`, `medium`, `large`) | `small` |
| `--output` | Percorso file di output | `<nome_audio>.txt` |
| `--print` | Stampa la trascrizione a schermo | — |

### Esempi

```bash
# Trascrizione base
python transcribe.py registrazione.mp3

# Modello più preciso
python transcribe.py registrazione.mp3 --model medium

# Stampa a schermo senza salvare su file
python transcribe.py registrazione.mp3 --print --output /dev/null
```

## Modelli disponibili

| Modello | Dimensione | Velocità | Precisione |
|---------|-----------|----------|------------|
| `tiny`  | 39 MB     | ⚡⚡⚡⚡ | ★☆☆☆ |
| `base`  | 74 MB     | ⚡⚡⚡   | ★★☆☆ |
| `small` | 244 MB    | ⚡⚡     | ★★★☆ |
| `medium`| 769 MB    | ⚡       | ★★★★ |
| `large` | 1.5 GB    | 🐢       | ★★★★ |

> Il modello viene scaricato automaticamente al primo utilizzo.
