"""
main.py – Entry point for the Personal Voice Assistant.

Orchestrates the listen → parse → respond loop by wiring together
the Listener, Commander, and Speaker modules.

Usage:
    python main.py               # defaults: pyttsx3 (offline TTS)
    python main.py --tts gtts    # use Google TTS (online)
"""

from __future__ import annotations

import argparse
import sys

from listener import Listener
from commander import Commander
from speaker import Speaker


# ------------------------------------------------------------------
# Banner
# ------------------------------------------------------------------

BANNER = r"""
╔══════════════════════════════════════════════╗
║       🎙️  Personal Voice Assistant  🎙️       ║
║                                              ║
║  Say a command — or "exit" to quit.          ║
║  See commands.md for supported commands.     ║
╚══════════════════════════════════════════════╝
"""


# ------------------------------------------------------------------
# Main loop
# ------------------------------------------------------------------

def main(tts_engine: str = "pyttsx3") -> None:
    """
    Run the assistant's listen → parse → speak loop.

    Args:
        tts_engine: Which TTS backend to use ("pyttsx3" or "gtts").
    """
    # Initialise components
    listener  = Listener()
    commander = Commander()
    speaker   = Speaker(engine=tts_engine)

    print(BANNER)
    speaker.speak("Hello! I'm your personal voice assistant. How can I help you?")

    while True:
        # 1. Listen for user speech
        text = listener.listen()

        if text is None:
            # Recognition failed — prompt the user to try again
            speaker.speak("I didn't catch that. Could you say it again?")
            continue

        # 2. Parse intent and execute action
        response = commander.execute(text)

        # 3. Speak the response
        speaker.speak(response)

        # 4. Check exit flag
        if commander.should_quit:
            print("\n👋 Assistant terminated. See you next time!")
            break


# ------------------------------------------------------------------
# CLI entry point
# ------------------------------------------------------------------

def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Personal Voice Assistant — speak commands, get results.",
    )
    parser.add_argument(
        "--tts",
        choices=["pyttsx3", "gtts"],
        default="pyttsx3",
        help="Text-to-Speech engine to use (default: pyttsx3).",
    )
    return parser.parse_args()


if __name__ == "__main__":
    try:
        args = parse_args()
        main(tts_engine=args.tts)
    except KeyboardInterrupt:
        print("\n\n👋 Interrupted. Goodbye!")
        sys.exit(0)
