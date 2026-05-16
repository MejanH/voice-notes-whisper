# Voice Notes

A simple python script that transcribes audio files and improves the text by removing mistakes and stutters.

## Technologies Used
- **[Whisper](https://github.com/openai/whisper)**: Transcribes the audio (using the `turbo` model).
- **[Ollama](https://ollama.com/)**: Cleans up the raw transcription via a local LLM (using the `gemma4:latest` model).
- **uv**: Python package and project manager.

## Usage
Place your audio files in the `assets/` folder and run the script:
```bash
uv run python main.py
```