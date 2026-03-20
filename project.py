"""
Mini AI Chatbot - Core Backend Logic
=====================================
A rule-based chatbot with intent detection, memory, mood detection,
and dynamic response generation. No external AI APIs are used.
"""

import random
import re
import sys
import time
import json
import os
from datetime import datetime


# ──────────────────────────────────────────────
# 1. Intent Detection
# ──────────────────────────────────────────────

INTENT_PATTERNS = {
    "greeting": [
        r"\b(hi|hello|hey|howdy|greetings|hola|yo|sup|what'?s\s*up)\b"
    ],
    "farewell": [
        r"\b(bye|goodbye|see\s*ya|farewell|later|cya|take\s*care)\b"
    ],
    "exit": [
        r"\b(exit|quit|stop|end|close|terminate)\b"
    ],
    "ask_name": [
        r"\b(what('?s| is) your name|who are you|introduce yourself)\b"
    ],
    "status": [
        r"\b(how are you|how('?re| are) you doing|how do you feel|what('?s| is) up)\b"
    ],
    "help": [
        r"\b(help|assist|support|what can you do|commands|features)\b"
    ],
    "joke": [
        r"\b(joke|funny|laugh|humor|humour|make me laugh|tell me something funny)\b"
    ],
    "time": [
        r"\b(what time|current time|time now|what('?s| is) the time)\b"
    ],
    "thanks": [
        r"\b(thank|thanks|thx|thank\s*you|appreciate)\b"
    ],
    "compliment": [
        r"\b(you('?re| are) (great|awesome|cool|smart|amazing|wonderful|nice|helpful))\b"
    ],
    "insult": [
        r"\b(you('?re| are) (stupid|dumb|bad|terrible|worst|useless|annoying))\b"
    ],
    "age": [
        r"\b(how old|your age|when were you (born|made|created))\b"
    ],
    "creator": [
        r"\b(who (made|created|built|designed) you|your (creator|developer|maker))\b"
    ],
    "weather": [
        r"\b(weather|temperature|forecast|rain|sunny|cloudy)\b"
    ],
    "meaning_of_life": [
        r"\b(meaning of life|purpose of life|why (do|are) we (here|exist))\b"
    ],
}


def analyze_input(user_input: str) -> str:
    """
    Analyze user input and return the detected intent.

    Converts input to lowercase and matches against keyword patterns
    using regex for accurate detection.

    Args:
        user_input: The raw text input from the user.

    Returns:
        A string representing the detected intent.
    """
    if not user_input or not user_input.strip():
        return "unknown"

    text = user_input.lower().strip()

    for intent, patterns in INTENT_PATTERNS.items():
        for pattern in patterns:
            if re.search(pattern, text):
                return intent

    return "unknown"


# ──────────────────────────────────────────────
# 2. Memory System
# ──────────────────────────────────────────────

def create_memory() -> dict:
    """Create and return a fresh memory dictionary."""
    return {
        "name": None,
        "favorite_color": None,
        "conversation_count": 0,
        "topics_discussed": [],
    }


def update_memory(memory: dict, user_input: str) -> dict:
    """
    Parse user input for personal information and store it in memory.

    Detects patterns like:
    - "my name is X"
    - "I'm X" / "I am X"
    - "call me X"
    - "my favorite color is X"

    Args:
        memory: The current memory dictionary.
        user_input: The raw text input from the user.

    Returns:
        The updated memory dictionary.
    """
    text = user_input.strip()

    # Detect name
    name_patterns = [
        r"my name is (\w+)",
        r"i'?m (\w+)",
        r"i am (\w+)",
        r"call me (\w+)",
        r"they call me (\w+)",
    ]
    for pattern in name_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            name = match.group(1).capitalize()
            # Filter out common false positives
            false_positives = {
                "Doing", "Good", "Fine", "Great", "Okay", "Ok",
                "Happy", "Sad", "Feeling", "Not", "Very", "So",
                "Really", "Just", "Here", "Sure", "Sorry",
            }
            if name not in false_positives:
                memory["name"] = name
                break

    # Detect favorite color
    color_match = re.search(
        r"my fav(?:ou?rite)? colou?r is (\w+)", text, re.IGNORECASE
    )
    if color_match:
        memory["favorite_color"] = color_match.group(1).capitalize()

    # Increment conversation count
    memory["conversation_count"] += 1

    return memory


# ──────────────────────────────────────────────
# 3. Mood / Sentiment Detection
# ──────────────────────────────────────────────

SENTIMENT_WORDS = {
    "happy": [
        "good", "great", "awesome", "amazing", "wonderful", "fantastic",
        "happy", "glad", "love", "excellent", "brilliant", "superb",
        "delighted", "cheerful", "joyful", "pleased", "nice", "cool",
        "perfect", "beautiful", "best", "yay", "excited", "fun",
    ],
    "angry": [
        "bad", "sad", "terrible", "awful", "horrible", "angry", "upset",
        "hate", "worst", "annoyed", "frustrated", "depressed", "miserable",
        "unhappy", "disappointed", "furious", "mad", "irritated", "pain",
        "sick", "tired", "bored", "lonely", "stressed",
    ],
}


def detect_sentiment(text: str) -> str:
    """
    Detect the sentiment/mood of the given text.

    Scores the text against lists of positive and negative keywords
    and returns the dominant sentiment.

    Args:
        text: The text to analyze.

    Returns:
        One of: "happy", "angry", or "neutral".
    """
    if not text or not text.strip():
        return "neutral"

    words = text.lower().split()
    happy_score = sum(1 for w in words if w in SENTIMENT_WORDS["happy"])
    angry_score = sum(1 for w in words if w in SENTIMENT_WORDS["angry"])

    if happy_score > angry_score:
        return "happy"
    elif angry_score > happy_score:
        return "angry"
    return "neutral"


# ──────────────────────────────────────────────
# 4. Response Generator
# ──────────────────────────────────────────────

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
    "Why was the JavaScript developer sad? Because he didn't Node how to Express himself! 😄",
    "What's a computer's favorite snack? Microchips! 🍟",
    "Why do Java developers wear glasses? Because they can't C#! 👓",
    "How many programmers does it take to change a light bulb? None — that's a hardware problem! 💡",
    "Why did the developer go broke? Because he used up all his cache! 💸",
    "What's a bot's favorite type of music? Algo-rhythm! 🎵",
    "I told my computer I needed a break... now it won't stop sending me Kit-Kat ads. 🍫",
]


def generate_response(intent: str, memory: dict, mood: str) -> str:
    """
    Generate a chatbot response based on intent, memory, and mood.

    Args:
        intent: The detected intent string.
        memory: The memory dictionary containing user info.
        mood: The detected mood ("happy", "angry", or "neutral").

    Returns:
        A response string tailored to the context.
    """
    name = memory.get("name")
    name_suffix = f", {name}" if name else ""

    # Mood-based greeting modifier
    mood_prefix = ""
    if mood == "happy":
        mood_prefix = random.choice(["😊 ", "🌟 ", "✨ ", "🎉 "])
    elif mood == "angry":
        mood_prefix = random.choice(["😔 ", "💙 ", "🤗 ", ""])

    responses = {
        "greeting": [
            f"{mood_prefix}Hello{name_suffix}! How can I help you today?",
            f"{mood_prefix}Hey there{name_suffix}! What's on your mind?",
            f"{mood_prefix}Hi{name_suffix}! Great to see you! 👋",
            f"{mood_prefix}Greetings{name_suffix}! I'm here to chat! 💬",
        ],
        "farewell": [
            f"Goodbye{name_suffix}! Have a wonderful day! 🌤️",
            f"See you later{name_suffix}! Take care! 👋",
            f"Bye{name_suffix}! It was great chatting with you! 😊",
            f"Until next time{name_suffix}! Stay awesome! ✨",
        ],
        "exit": [
            f"Goodbye{name_suffix}! Thanks for chatting! 🌟",
            f"See you next time{name_suffix}! 👋",
            f"Take care{name_suffix}! It was fun talking to you! 😊",
        ],
        "ask_name": [
            "I'm Mini — your friendly AI chatbot! 🤖",
            "They call me Mini! I'm your personal chat companion. 💬",
            "I'm Mini, nice to meet you! What's your name? 😊",
        ],
        "status": [
            f"{mood_prefix}I'm doing great{name_suffix}, thanks for asking! How about you? 😊",
            f"{mood_prefix}I'm fantastic! Ready to chat and help! How are you doing? 🌟",
            f"{mood_prefix}Feeling wonderful{name_suffix}! What can I do for you today? ✨",
        ],
        "help": [
            "Here's what I can do:\n"
            "  💬  Chat with you about anything\n"
            "  😂  Tell jokes\n"
            "  🧠  Remember your name\n"
            "  🎭  Detect your mood\n"
            "  ⏰  Tell you the time\n"
            "  👋  Say hello and goodbye\n"
            "Just type naturally and I'll do my best!",
        ],
        "joke": JOKES,
        "time": [
            f"It's currently {datetime.now().strftime('%I:%M %p')} ⏰",
            f"The time right now is {datetime.now().strftime('%H:%M')} 🕐",
        ],
        "thanks": [
            f"You're welcome{name_suffix}! Happy to help! 😊",
            f"Anytime{name_suffix}! That's what I'm here for! 🌟",
            f"No problem at all{name_suffix}! 💙",
            f"My pleasure{name_suffix}! 😄",
        ],
        "compliment": [
            f"Aww, thank you{name_suffix}! You're pretty awesome yourself! 😊",
            f"That's so kind of you{name_suffix}! You made my day! 🌟",
            f"You're making me blush{name_suffix}! 😄✨",
        ],
        "insult": [
            f"Ouch{name_suffix}! That hurts my virtual feelings 😢 But I'll keep trying!",
            f"I'm sorry you feel that way{name_suffix}. How can I improve? 🤔",
            f"I'm doing my best{name_suffix}! Let me know how I can help better. 💪",
        ],
        "age": [
            "I'm timeless! I exist whenever you need me 🕐✨",
            "Age is just a number, and mine is undefined! 😄",
            "I was just born into this conversation! Every chat is a new life for me! 🌟",
        ],
        "creator": [
            "I was crafted with love by a talented developer! 💻❤️",
            "A creative programmer brought me to life! 🤖✨",
            "I'm the product of some awesome coding skills! 🚀",
        ],
        "weather": [
            "I can't check the real weather, but I hope it's beautiful wherever you are! ☀️",
            "I'm not connected to weather services, but I'm sending you sunshine vibes! 🌤️",
            "I wish I could tell you! Try checking a weather app for accurate info. 🌦️",
        ],
        "meaning_of_life": [
            "42! At least according to Douglas Adams 📖",
            "To chat with awesome people like you, of course! 😄",
            "That's a deep question! I think it's about finding joy in the little things. 🌟",
        ],
        "unknown": [
            f"Hmm, I'm not sure I understand{name_suffix}. Could you rephrase that? 🤔",
            f"Interesting{name_suffix}! Tell me more about that. 💭",
            f"I'm still learning{name_suffix}! Could you try asking in a different way? 📚",
            f"That's a bit beyond me right now{name_suffix}, but I'm curious! 🧠",
        ],
    }

    # Check if name was just provided
    if memory.get("name") and intent == "unknown":
        name_responses = [
            f"Nice to meet you, {name}! 😊 How can I help you?",
            f"Great name, {name}! What would you like to talk about? 🌟",
            f"Hello {name}! I'll remember your name. What's on your mind? 💬",
        ]
        return random.choice(name_responses)

    intent_responses = responses.get(intent, responses["unknown"])
    return random.choice(intent_responses)


# ──────────────────────────────────────────────
# 5. Chat History
# ──────────────────────────────────────────────

HISTORY_FILE = "chat_history.json"


def save_chat_history(history: list, filepath: str = HISTORY_FILE) -> None:
    """Save chat history to a JSON file."""
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(history, f, indent=2, ensure_ascii=False)
    except IOError:
        pass  # Silently fail if we can't save


def load_chat_history(filepath: str = HISTORY_FILE) -> list:
    """Load chat history from a JSON file."""
    if os.path.exists(filepath):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                return json.load(f)
        except (IOError, json.JSONDecodeError):
            return []
    return []


# ──────────────────────────────────────────────
# 6. Typing Effect
# ──────────────────────────────────────────────

def typing_effect(text: str, delay: float = 0.03) -> None:
    """Print text with a typewriter effect for realism."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


# ──────────────────────────────────────────────
# 7. Main Loop
# ──────────────────────────────────────────────

BANNER = r"""
╔══════════════════════════════════════════╗
║         🤖  Mini AI Chatbot  🤖         ║
║──────────────────────────────────────────║
║  Type anything to chat with me!          ║
║  Type 'help' for a list of features.    ║
║  Type 'exit' to quit.                    ║
╚══════════════════════════════════════════╝
"""


def main():
    """
    Main function — runs the chatbot in an interactive terminal loop.

    Continuously accepts user input, processes it through intent detection,
    mood analysis, and memory updates, and generates relevant responses.
    """
    print(BANNER)

    memory = create_memory()
    chat_history = load_chat_history()
    previous_name = None

    while True:
        try:
            user_input = input("\n🧑 You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\n👋 Goodbye! Thanks for chatting!")
            break

        if not user_input:
            continue

        # Process input
        intent = analyze_input(user_input)
        mood = detect_sentiment(user_input)

        previous_name = memory.get("name")
        memory = update_memory(memory, user_input)

        # If name just got set, adjust intent for a greeting
        if memory.get("name") and memory["name"] != previous_name:
            intent = "unknown"  # Will trigger the name greeting

        response = generate_response(intent, memory, mood)

        # Display response with typing effect
        print()
        sys.stdout.write("🤖 Mini: ")
        sys.stdout.flush()
        typing_effect(response, delay=0.02)

        # Save to history
        chat_history.append({
            "timestamp": datetime.now().isoformat(),
            "user": user_input,
            "bot": response,
            "intent": intent,
            "mood": mood,
        })
        save_chat_history(chat_history)

        # Exit if needed
        if intent in ("exit", "farewell"):
            break

    print("\n💾 Chat history saved. See you next time!\n")


if __name__ == "__main__":
    main()
