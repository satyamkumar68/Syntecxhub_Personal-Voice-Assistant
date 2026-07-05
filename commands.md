# 📋 Supported Commands

| Voice Command | What It Does | Example |
|---|---|---|
| **"open \<app\>"** | Launches a desktop application | *"Open notepad"*, *"Open calculator"* |
| **"search \<query\>"** | Opens a Google search in your browser | *"Search Python tutorials"* |
| **"google \<query\>"** | Same as search | *"Google weather tomorrow"* |
| **"time"** | Tells the current local time | *"What time is it?"* |
| **"date"** / **"today"** | Tells today's date | *"What's the date?"* |
| **"weather \<city\>"** | Fetches current weather (OpenWeatherMap) | *"Weather in London"* |
| **"exit"** / **"quit"** / **"stop"** / **"goodbye"** | Shuts down the assistant | *"Exit"* |

---

## 🖥️ App Aliases (Windows)

The `open` command recognises these aliases out of the box:

| Alias | Application |
|---|---|
| `notepad` | Notepad |
| `calculator` / `calc` | Calculator |
| `paint` | MS Paint |
| `browser` / `chrome` | Google Chrome |
| `edge` | Microsoft Edge |
| `explorer` | File Explorer |
| `cmd` / `terminal` | Command Prompt |
| `word` | Microsoft Word |
| `excel` | Microsoft Excel |
| `powerpoint` | Microsoft PowerPoint |
| `vscode` / `code` | Visual Studio Code |

> **Tip:** If the app name isn't in the alias list the assistant will try to launch it directly — this works for any executable on your system `PATH`.

---

## 🌤️ Weather Setup

Weather queries require a **free** [OpenWeatherMap](https://openweathermap.org/api) API key.

Set it as an environment variable before running the assistant:

```bash
# Windows (PowerShell)
$env:OWM_API_KEY = "your_api_key_here"

# Linux / macOS
export OWM_API_KEY="your_api_key_here"
```
