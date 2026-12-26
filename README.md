[Python projects](https://github.com/satyamkumar68/satyamkumar68/blob/main/LEARNING.md) &nbsp; / &nbsp; Speech interfaces

# Personal Voice Assistant

Review [the available commands](commands.md) before enabling the microphone. [Speech recognition](listener.py) uses Google and requires a connection. Speech output can run locally with pyttsx3.


## Features

- **Speech-to-Text** — Captures microphone input via Google Web Speech API
- **Text-to-Speech** — Responds aloud using pyttsx3 (offline) or gTTS (online)
- **App Launcher** — Open desktop apps by name (*"Open notepad"*)
- **Web Search** — Google anything by voice (*"Search Python tutorials"*)
- **Date & Time** — Ask for the current time or date
- **Weather** — Live weather via OpenWeatherMap (*"Weather in Tokyo"*)
- **Graceful Error Handling** — Mic failures, network errors, and unknown commands are handled without crashing

---

## Project Structure

```
Personal Voice Assistant/
├── main.py          # Entry point – listen → parse → respond loop
├── listener.py      # Microphone capture + Speech-to-Text
├── commander.py     # Intent parsing + action execution
├── speaker.py       # Text-to-Speech wrapper (pyttsx3 / gTTS)
├── commands.md      # Full list of supported voice commands
├── requirements.txt # Python dependencies
└── README.md        # This file
```

---

## Quick Start

### 1. Prerequisites

- **Python 3.10+**
- A working **microphone**
- **PyAudio** (required by SpeechRecognition for mic access)

> **Windows PyAudio tip:** If `pip install PyAudio` fails, install from the pre-built wheel:
> ```bash
> pip install pipwin
> pipwin install pyaudio
> ```
> Or download a `.whl` from [Christoph Gohlke's archive](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio).

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. (Optional) Set OpenWeatherMap API Key

Weather commands require a free API key from [openweathermap.org](https://openweathermap.org/api):

```powershell
# PowerShell
$env:OWM_API_KEY = "your_key_here"
```

```bash
# Linux / macOS
export OWM_API_KEY="your_key_here"
```

### 4. Run the Assistant

```bash
# Default — offline TTS (pyttsx3)
python main.py

# Online TTS (gTTS — higher quality, needs internet)
python main.py --tts gtts
```

---

## Supported Commands

| Command | Example |
|---|---|
| Open an app | *"Open calculator"* |
| Google search | *"Search machine learning"* |
| Current time | *"What time is it?"* |
| Current date | *"What's the date?"* / *"Today"* |
| Weather | *"Weather in New York"* |
| Quit | *"Exit"* / *"Quit"* / *"Goodbye"* |

See **[commands.md](commands.md)** for the full list including app aliases.

---

## Configuration

| Setting | Location | Default |
|---|---|---|
| TTS engine | CLI flag `--tts` | `pyttsx3` |
| OpenWeatherMap key | Env var `OWM_API_KEY` | *(none)* |
| App aliases | `commander.py` → `APP_ALIASES` | Windows defaults |
| Mic energy threshold | `listener.py` → `Listener.__init__` | `4000` |
| Speech rate | `speaker.py` → `Speaker.__init__` | `175 wpm` |

---

## Tech Stack

| Component | Library |
|---|---|
| Speech Recognition | [SpeechRecognition](https://pypi.org/project/SpeechRecognition/) + Google STT |
| Text-to-Speech | [pyttsx3](https://pypi.org/project/pyttsx3/) (offline) / [gTTS](https://pypi.org/project/gTTS/) (online) |
| Weather API | [OpenWeatherMap](https://openweathermap.org/api) via `requests` |
| Web Search | `webbrowser` (stdlib) |
| App Launching | `subprocess` (stdlib) |

---

## License

This project is provided as-is for personal and educational use.

