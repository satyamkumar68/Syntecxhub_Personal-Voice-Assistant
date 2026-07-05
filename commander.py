"""
commander.py – Intent parsing and action execution.

Maps spoken text to actions using simple rule-based keyword matching.
Each handler returns a text response for the TTS engine to speak.

Supported intents:
  • open <application>       – launches an app via subprocess
  • search <query>           – opens a Google search in the browser
  • time                     – current time
  • date / today             – current date
  • weather <city>           – current weather via OpenWeatherMap
  • exit / quit / stop       – signals the assistant to shut down
"""

from __future__ import annotations

import datetime
import os
import platform
import re
import subprocess
import webbrowser

import requests


# ------------------------------------------------------------------
# Configuration
# ------------------------------------------------------------------

# Set your OpenWeatherMap API key as an environment variable,
# or replace the fallback string below with your own key.
OWM_API_KEY: str = os.getenv("OWM_API_KEY", "YOUR_API_KEY_HERE")

# App aliases → executable paths (Windows-centric; extend as needed)
APP_ALIASES: dict[str, str] = {
    "notepad":    "notepad.exe",
    "calculator": "calc.exe",
    "calc":       "calc.exe",
    "paint":      "mspaint.exe",
    "browser":    "start chrome",
    "chrome":     "start chrome",
    "edge":       "start msedge",
    "explorer":   "explorer.exe",
    "cmd":        "cmd.exe",
    "terminal":   "cmd.exe",
    "word":       "start winword",
    "excel":      "start excel",
    "powerpoint": "start powerpnt",
    "vscode":     "code",
    "code":       "code",
}


# ------------------------------------------------------------------
# Commander class
# ------------------------------------------------------------------

class Commander:
    """Parses spoken text into intents and executes the matching action."""

    # Ordered list of (regex_pattern, handler_method) pairs.
    # First match wins, so more specific patterns come first.
    INTENT_PATTERNS: list[tuple[str, str]] = [
        (r"\b(?:exit|quit|stop|goodbye|bye)\b",          "_handle_exit"),
        (r"\bopen\s+(.+)",                                "_handle_open"),
        (r"\b(?:search|google|look up|find)\s+(.+)",      "_handle_search"),
        (r"\bweather\s+(?:in\s+|for\s+|at\s+)?(.+)",     "_handle_weather"),
        (r"\b(?:what\s+)?time\b",                         "_handle_time"),
        (r"\b(?:what(?:'s|\s+is)\s+(?:the\s+)?)?date\b",  "_handle_date"),
        (r"\btoday\b",                                     "_handle_date"),
    ]

    def __init__(self) -> None:
        self.should_quit: bool = False

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def execute(self, text: str) -> str:
        """
        Match *text* against known intents and execute the first match.

        Args:
            text: Transcribed user speech (lowercase).

        Returns:
            A response string for the TTS engine.
        """
        for pattern, handler_name in self.INTENT_PATTERNS:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                handler = getattr(self, handler_name)
                return handler(match)

        # Fallback – no pattern matched
        return self._handle_unknown(text)

    # ------------------------------------------------------------------
    # Intent handlers
    # ------------------------------------------------------------------

    def _handle_exit(self, _match: re.Match) -> str:
        """Signal the main loop to terminate."""
        self.should_quit = True
        return "Goodbye! Have a great day."

    def _handle_open(self, match: re.Match) -> str:
        """Launch a desktop application by name."""
        app_name = match.group(1).strip()
        executable = APP_ALIASES.get(app_name)

        if executable is None:
            # Try launching the raw name as a command (works if it's on PATH)
            executable = app_name

        try:
            if platform.system() == "Windows":
                # shell=True lets us use 'start' commands
                subprocess.Popen(executable, shell=True)
            else:
                subprocess.Popen(executable, shell=True)
            return f"Opening {app_name}."
        except Exception as exc:
            return f"Sorry, I couldn't open {app_name}: {exc}"

    def _handle_search(self, match: re.Match) -> str:
        """Open a Google search for the given query."""
        query = match.group(1).strip()
        url = f"https://www.google.com/search?q={query}"
        webbrowser.open(url)
        return f"Searching Google for \"{query}\"."

    def _handle_time(self, _match: re.Match) -> str:
        """Return the current local time."""
        now = datetime.datetime.now()
        return f"The current time is {now.strftime('%I:%M %p')}."

    def _handle_date(self, _match: re.Match) -> str:
        """Return today's date."""
        today = datetime.date.today()
        return f"Today is {today.strftime('%A, %B %d, %Y')}."

    def _handle_weather(self, match: re.Match) -> str:
        """
        Fetch current weather for a city from OpenWeatherMap.

        Requires a valid API key in the OWM_API_KEY env-var or constant.
        """
        city = match.group(1).strip()

        if OWM_API_KEY == "YOUR_API_KEY_HERE":
            return (
                "Weather lookups require an OpenWeatherMap API key. "
                "Set the OWM_API_KEY environment variable and try again."
            )

        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {"q": city, "appid": OWM_API_KEY, "units": "metric"}

        try:
            resp = requests.get(url, params=params, timeout=10)
            resp.raise_for_status()
            data = resp.json()

            temp       = data["main"]["temp"]
            feels_like = data["main"]["feels_like"]
            humidity   = data["main"]["humidity"]
            desc       = data["weather"][0]["description"]

            return (
                f"Weather in {city}: {desc}, "
                f"{temp}°C (feels like {feels_like}°C), "
                f"humidity {humidity}%."
            )
        except requests.ConnectionError:
            return "I couldn't reach the weather service. Check your internet connection."
        except requests.HTTPError as exc:
            if exc.response is not None and exc.response.status_code == 404:
                return f"I couldn't find weather data for \"{city}\". Check the city name."
            return f"Weather request failed: {exc}"
        except (requests.Timeout, requests.RequestException) as exc:
            return f"Weather request error: {exc}"
        except (KeyError, IndexError):
            return "I received unexpected data from the weather service."

    @staticmethod
    def _handle_unknown(text: str) -> str:
        """Fallback when no intent is matched."""
        return f"Sorry, I didn't understand \"{text}\". Say \"help\" or check the commands list."
