import os
import time
import webbrowser
from datetime import datetime
from urllib.parse import quote_plus

import speech_recognition as sr
import pyttsx3

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None


# ==================================================
#                  CONFIGURATION
# ==================================================

# OpenRouter API Key and configuration
API_KEY = os.environ.get("OPENROUTER_API_KEY", "")
BASE_URL = "https://openrouter.ai/api/v1"
MODEL = "nvidia/nemotron-3-super-120b-a12b"
MAX_TOKENS = 500

LANGUAGE = "en-IN"

client = None
AI_AVAILABLE = False


# ==================================================
#              OPENROUTER / AI SETUP
# ==================================================

if OpenAI is None:
    print("ERROR: OpenAI package is not installed.")
    print("Run: python -m pip install openai")

elif not API_KEY or API_KEY == "":
    print("ERROR: Please set the OPENROUTER_API_KEY environment variable.")

else:
    try:
        client = OpenAI(
            base_url=BASE_URL,
            api_key=API_KEY,
            timeout=30,
            max_retries=2,
        )
        AI_AVAILABLE = True

    except Exception as error:
        print("OpenRouter initialization error:")
        print(type(error).__name__, str(error))


# ==================================================
#                  SPEECH SETUP
# ==================================================

try:
    engine = pyttsx3.init()
    engine.setProperty("rate", 170)
    engine.setProperty("volume", 1.0)

except Exception as error:
    engine = None
    print("Speech engine initialization error:", error)


recognizer = sr.Recognizer()
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 0.8

history = []


# ==================================================
#                    SPEAK
# ==================================================

def speak(text):
    print("\nJARVIS:", text)

    if engine is None:
        return

    try:
        engine.say(str(text))
        engine.runAndWait()

    except Exception as error:
        print("Speech output error:", error)


# ==================================================
#                    AI ANSWERS
# ==================================================

def ask_ai(question):
    global history

    if client is None:
        return (
            "AI is not configured. Please set the "
            "OPENROUTER_API_KEY environment variable."
        )

    try:
        messages = [
            {
                "role": "system",
                "content": (
                    "You are JARVIS, a helpful voice assistant. "
                    "Answer clearly and naturally. Keep spoken "
                    "answers concise unless more detail is requested. "
                    "Avoid using markdown symbols like asterisks or bullet points since your response will be spoken aloud."
                ),
            }
        ] + history + [
            {
                "role": "user",
                "content": question,
            }
        ]

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            max_tokens=MAX_TOKENS,
        )

        answer = ""
        if response.choices and len(response.choices) > 0:
            answer = (response.choices[0].message.content or "").strip()

        if not answer:
            return "I did not receive an answer."

        history = history + [
            {
                "role": "user",
                "content": question,
            },
            {
                "role": "assistant",
                "content": answer,
            }
        ]

        # Keep recent conversation history manageable.
        history = history[-12:]

        return answer

    except Exception as error:
        error_type = type(error).__name__

        # Print the diagnostic, never print the API key.
        print(f"\nAI ERROR [{error_type}]: {error}")

        if error_type == "AuthenticationError":
            return (
                "Your API key is invalid or revoked. "
                "Please check your API key."
            )

        if error_type == "PermissionDeniedError":
            return (
                "Your API project does not have permission "
                "to access this model or resource."
            )

        if error_type == "RateLimitError":
            return (
                "The API request was rate limited or your "
                "quota may be exhausted. Check your API usage "
                "and billing."
            )

        if getattr(error, "status_code", None) == 402 or "402" in str(error):
            return (
                "Insufficient OpenRouter credits or token limit exceeded. "
                "Check your OpenRouter account balance."
            )

        if error_type in {
            "APIConnectionError",
            "APITimeoutError",
        }:
            return (
                "I could not connect to the AI service. "
                "Please check your internet connection."
            )

        if error_type == "NotFoundError":
            return (
                f"The model {MODEL} was not found or is not "
                "available to your API project. Check MODEL "
                "at the top of main.py."
            )

        return (
            "The AI request failed. Please check the "
            "error details printed in your terminal."
        )


# ==================================================
#                 COMMAND HANDLER
# ==================================================

def process_command(command):
    command = command.lower().strip()
    command = command.strip(" .,!?")

    if not command:
        return True

    print("Processing:", command)

    # Exit commands
    if command in {
        "stop jarvis",
        "exit jarvis",
        "quit jarvis",
        "shutdown jarvis",
        "goodbye jarvis",
    }:
        speak("Goodbye.")
        return False

    # Time
    if (
        command in {"time", "tell me the time"}
        or "what time is it" in command
    ):
        now = datetime.now().strftime("%I:%M %p")
        speak("The time is " + now)
        return True

    # Date
    if (
        "date" in command
        or "what day is it" in command
        or "today's date" in command
    ):
        today = datetime.now().strftime("%A, %d %B %Y")
        speak("Today is " + today)
        return True

    # Websites
    websites = {
        "google": "https://www.google.com",
        "youtube": "https://www.youtube.com",
        "facebook": "https://www.facebook.com",
        "instagram": "https://www.instagram.com",
        "github": "https://github.com",
        "chatgpt": "https://chatgpt.com",
        "twitter": "https://x.com",
        "linkedin": "https://www.linkedin.com",
        "reddit": "https://www.reddit.com",
        "wikipedia": "https://www.wikipedia.org",
        "stackoverflow": "https://stackoverflow.com",
        "amazon": "https://www.amazon.com",
        "netflix": "https://www.netflix.com",
        "spotify": "https://www.spotify.com",
        "twitch": "https://www.twitch.tv",
        "discord": "https://discord.com",
        "whatsapp": "https://web.whatsapp.com",
        "telegram": "https://web.telegram.org",
        "gmail": "https://mail.google.com",
        "yahoo": "https://mail.yahoo.com",
        "outlook": "https://outlook.live.com",
        "duckduckgo": "https://duckduckgo.com",
        "bing": "https://www.bing.com",
        "yandex": "https://yandex.com",
        "quora": "https://www.quora.com",
        "medium": "https://medium.com",
        "imdb": "https://www.imdb.com",
        "claude": "https://www.anthropic.com/claude",
        "chatsonic": "https://writesonic.com/chat",
        "chatgpt4": "https://chat.openai.com",
        "openai": "https://platform.openai.com",
 
    }

    for name, url in websites.items():
        if command in {
            "open " + name,
            "launch " + name,
            "open " + name + " website",
        }:
            speak("Opening " + name)
            webbrowser.open(url)
            return True

    # Google search
    prefixes = (
        "search google for ",
        "search for ",
        "google search ",
    )

    for prefix in prefixes:
        if command.startswith(prefix):
            query = command[len(prefix):].strip()

            if query:
                url = (
                    "https://www.google.com/search?q="
                    + quote_plus(query)
                )

                webbrowser.open(url)
                speak("Searching Google for " + query)

            return True

    # General AI questions
    speak(ask_ai(command))
    return True


# ==================================================
#                  SPEECH INPUT
# ==================================================

def listen_once():
    try:
        with sr.Microphone() as source:
            print("\nListening... Speak a complete command.")

            audio = recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=8,
            )

        text = recognizer.recognize_google(
            audio,
            language=LANGUAGE,
        ).strip()

        if text:
            print("YOU:", text)

        return text

    except sr.WaitTimeoutError:
        print("No speech detected.")

    except sr.UnknownValueError:
        print("Speech unclear. Please try again.")

    except sr.RequestError as error:
        print("Speech recognition service error:", error)
        time.sleep(2)

    except OSError as error:
        print("Microphone error:", error)
        time.sleep(2)

    return None


# ==================================================
#                    VOICE MODE
# ==================================================

def voice_mode():
    speak(
        "Voice mode is ready. Say Jarvis, open your required site, "
        "or simply say open Google."
    )

    while True:
        try:
            command = listen_once()

            if not command:
                continue

            # Wake word is optional.
            lowered = command.lower().strip()

            if lowered.startswith("jarvis"):
                command = command[len("jarvis"):].strip(
                    " ,.!?"
                )

                if not command:
                    speak("Yes, I am listening.")
                    command = listen_once()

                    if not command:
                        continue

            if not process_command(command):
                break

        except KeyboardInterrupt:
            speak("Voice mode stopped.")
            break

        except Exception as error:
            print(
                "Unexpected voice error:",
                type(error).__name__,
                str(error),
            )
            time.sleep(1)


# ==================================================
#                     TEXT MODE
# ==================================================

def text_mode():
    speak("Text mode is ready.")

    while True:
        try:
            command = input("YOU: ").strip()

            if not command:
                continue

            if not process_command(command):
                break

        except (KeyboardInterrupt, EOFError):
            print("\nLeaving text mode.")
            break


# ==================================================
#                       MAIN
# ==================================================

def main():
    print("=" * 45)
    print("          JARVIS AI ASSISTANT")
    print("=" * 45)

    print("OpenAI package available:", OpenAI is not None)
    print("API key entered:", bool(
        API_KEY and API_KEY != "PASTE_YOUR_API_KEY_HERE"
    ))
    print("AI client configured:", AI_AVAILABLE)
    print("Configured model:", MODEL)
    print("Speech language:", LANGUAGE)

    if not AI_AVAILABLE:
        print(
            "\nAI setup is incomplete. Website, date/time, "
            "and other local commands can still work."
        )

    # Calibrate microphone.
    try:
        with sr.Microphone() as source:
            print("\nCalibrating microphone. Please stay quiet...")

            recognizer.adjust_for_ambient_noise(
                source,
                duration=1,
            )

        print("Microphone ready.")

    except (OSError, AttributeError) as error:
        print("Microphone initialization failed:", error)
        print("You can still use text mode.")

        text_mode()

        if engine is not None:
            engine.stop()

        return

    while True:
        print("\n1. Voice mode")
        print("2. Text mode")
        print("3. Exit")

        try:
            choice = input("Choose 1, 2, or 3: ").strip()

            if choice == "1":
                voice_mode()

            elif choice == "2":
                text_mode()

            elif choice == "3":
                print("JARVIS offline.")
                break

            else:
                print("Invalid choice. Enter 1, 2, or 3.")

        except KeyboardInterrupt:
            print("\nJARVIS offline.")
            break

    if engine is not None:
        try:
            engine.stop()
        except Exception:
            pass


if __name__ == "__main__":
    main()