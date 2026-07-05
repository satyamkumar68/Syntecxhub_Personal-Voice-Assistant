"""
speaker.py – Text-to-Speech wrapper.

Provides a unified Speaker class that can use either:
  • pyttsx3  (offline, default)
  • gTTS     (online, higher quality)

The engine is selected at construction time; callers just invoke speak().
"""

from __future__ import annotations

import os
import tempfile


class Speaker:
    """Converts text to audible speech."""

    def __init__(self, engine: str = "pyttsx3", rate: int = 175, volume: float = 1.0):
        """
        Initialise the TTS engine.

        Args:
            engine: "pyttsx3" for offline or "gtts" for online TTS.
            rate:   Speech rate in words-per-minute (pyttsx3 only).
            volume: Volume level 0.0 – 1.0 (pyttsx3 only).
        """
        self.engine_name = engine.lower()

        if self.engine_name == "pyttsx3":
            self._init_pyttsx3(rate, volume)
        elif self.engine_name == "gtts":
            # gTTS objects are created per-call; nothing to initialise.
            pass
        else:
            raise ValueError(f"Unsupported TTS engine: {engine!r}. Use 'pyttsx3' or 'gtts'.")

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def speak(self, text: str) -> None:
        """
        Speak the given text aloud.

        Args:
            text: The sentence to speak.
        """
        if not text:
            return

        print(f"🔊 Assistant: {text}")

        try:
            if self.engine_name == "pyttsx3":
                self._speak_pyttsx3(text)
            else:
                self._speak_gtts(text)
        except Exception as exc:
            # Never let TTS crash the assistant
            print(f"⚠️  TTS error ({self.engine_name}): {exc}")

    # ------------------------------------------------------------------
    # pyttsx3 backend
    # ------------------------------------------------------------------

    def _init_pyttsx3(self, rate: int, volume: float) -> None:
        """Initialise the pyttsx3 engine with desired rate and volume."""
        import pyttsx3

        self._engine = pyttsx3.init()
        self._engine.setProperty("rate", rate)
        self._engine.setProperty("volume", volume)

        # Pick a reasonable voice (first available)
        voices = self._engine.getProperty("voices")
        if voices:
            self._engine.setProperty("voice", voices[0].id)

    def _speak_pyttsx3(self, text: str) -> None:
        """Speak using the local pyttsx3 engine."""
        self._engine.say(text)
        self._engine.runAndWait()

    # ------------------------------------------------------------------
    # gTTS backend
    # ------------------------------------------------------------------

    @staticmethod
    def _speak_gtts(text: str) -> None:
        """
        Speak using Google Text-to-Speech (requires internet).

        Saves a temp MP3 and plays it via the OS default player.
        """
        from gtts import gTTS

        tts = gTTS(text=text, lang="en")

        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as fp:
            tmp_path = fp.name
            tts.save(tmp_path)

        try:
            # Cross-platform playback
            if os.name == "nt":
                # Windows – use the built-in media player via start
                os.system(f'start /min "" "{tmp_path}"')
            elif os.name == "posix":
                # macOS / Linux
                os.system(f'mpg123 -q "{tmp_path}" 2>/dev/null '
                          f'|| afplay "{tmp_path}" 2>/dev/null '
                          f'|| play "{tmp_path}" 2>/dev/null')
        finally:
            # Small delay to let the player grab the file, then clean up
            import time
            time.sleep(2)
            try:
                os.unlink(tmp_path)
            except OSError:
                pass
