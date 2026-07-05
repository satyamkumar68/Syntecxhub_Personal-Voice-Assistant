"""
listener.py – Microphone capture and Speech-to-Text conversion.

Uses the SpeechRecognition library to capture audio from the default
microphone and convert it to text via Google's free STT API.
Handles ambient noise calibration, mic errors, and network failures.
"""

import speech_recognition as sr


class Listener:
    """Captures microphone input and returns transcribed text."""

    def __init__(self, energy_threshold: int = 4000, pause_threshold: float = 1.0):
        """
        Initialise the recogniser and microphone.

        Args:
            energy_threshold: Minimum audio energy to consider for recording.
            pause_threshold:  Seconds of silence before a phrase is considered complete.
        """
        self.recogniser = sr.Recognizer()
        self.recogniser.energy_threshold = energy_threshold
        self.recogniser.pause_threshold = pause_threshold

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def listen(self) -> str | None:
        """
        Listen for a single phrase from the microphone and return
        the transcribed text in lowercase, or None on failure.

        Returns:
            Transcribed text (lowercase) or None if recognition fails.
        """
        try:
            with sr.Microphone() as source:
                # Brief ambient-noise calibration on every call
                self.recogniser.adjust_for_ambient_noise(source, duration=0.5)
                print("🎤 Listening …")
                audio = self.recogniser.listen(source)

            return self._transcribe(audio)

        except sr.WaitTimeoutError:
            print("⚠️  No speech detected (timed-out).")
            return None

        except OSError as exc:
            # Covers "no default input device", permission errors, etc.
            print(f"⚠️  Microphone error: {exc}")
            return None

    # ------------------------------------------------------------------
    # Internals
    # ------------------------------------------------------------------

    def _transcribe(self, audio: sr.AudioData) -> str | None:
        """
        Transcribe an AudioData object using Google Web Speech API.

        Falls back gracefully on network or recognition errors.
        """
        try:
            text = self.recogniser.recognize_google(audio)
            print(f"🗣️  You said: \"{text}\"")
            return text.lower()

        except sr.UnknownValueError:
            print("⚠️  Could not understand audio.")
            return None

        except sr.RequestError as exc:
            print(f"⚠️  Google STT request failed: {exc}")
            return None
