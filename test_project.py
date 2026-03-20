"""
Mini AI Chatbot - Test Suite
==============================
Comprehensive pytest tests for all core chatbot functions.
"""

import pytest
from project import (
    analyze_input,
    update_memory,
    detect_sentiment,
    generate_response,
    create_memory,
)


# ──────────────────────────────────────────────
# Tests for analyze_input()
# ──────────────────────────────────────────────

class TestAnalyzeInput:
    """Tests for the intent detection function."""

    def test_greeting_hello(self):
        assert analyze_input("hello") == "greeting"

    def test_greeting_hi(self):
        assert analyze_input("hi") == "greeting"

    def test_greeting_hey(self):
        assert analyze_input("hey there") == "greeting"

    def test_greeting_howdy(self):
        assert analyze_input("howdy partner") == "greeting"

    def test_exit_exit(self):
        assert analyze_input("exit") == "exit"

    def test_exit_quit(self):
        assert analyze_input("quit") == "exit"

    def test_exit_stop(self):
        assert analyze_input("stop") == "exit"

    def test_farewell_bye(self):
        assert analyze_input("bye") == "farewell"

    def test_farewell_goodbye(self):
        assert analyze_input("goodbye") == "farewell"

    def test_farewell_see_ya(self):
        assert analyze_input("see ya later") == "farewell"

    def test_ask_name(self):
        assert analyze_input("what is your name") == "ask_name"

    def test_ask_name_contraction(self):
        assert analyze_input("what's your name") == "ask_name"

    def test_status(self):
        assert analyze_input("how are you") == "status"

    def test_status_doing(self):
        assert analyze_input("how are you doing") == "status"

    def test_help(self):
        assert analyze_input("help") == "help"

    def test_help_what_can_you_do(self):
        assert analyze_input("what can you do") == "help"

    def test_joke(self):
        assert analyze_input("tell me a joke") == "joke"

    def test_time(self):
        assert analyze_input("what time is it") == "time"

    def test_thanks(self):
        assert analyze_input("thank you") == "thanks"

    def test_thanks_thx(self):
        assert analyze_input("thx") == "thanks"

    def test_compliment(self):
        assert analyze_input("you are awesome") == "compliment"

    def test_insult(self):
        assert analyze_input("you are stupid") == "insult"

    def test_age(self):
        assert analyze_input("how old are you") == "age"

    def test_creator(self):
        assert analyze_input("who made you") == "creator"

    def test_weather(self):
        assert analyze_input("what's the weather like") == "weather"

    def test_meaning_of_life(self):
        assert analyze_input("what is the meaning of life") == "meaning_of_life"

    def test_unknown(self):
        assert analyze_input("blorg flimflam") == "unknown"

    def test_empty_string(self):
        assert analyze_input("") == "unknown"

    def test_whitespace_only(self):
        assert analyze_input("   ") == "unknown"

    def test_case_insensitive(self):
        assert analyze_input("HELLO") == "greeting"

    def test_case_insensitive_mixed(self):
        assert analyze_input("HeLLo ThErE") == "greeting"


# ──────────────────────────────────────────────
# Tests for update_memory()
# ──────────────────────────────────────────────

class TestUpdateMemory:
    """Tests for the memory update function."""

    def test_name_extraction_my_name_is(self):
        memory = create_memory()
        update_memory(memory, "my name is John")
        assert memory["name"] == "John"

    def test_name_extraction_i_am(self):
        memory = create_memory()
        update_memory(memory, "I am Sarah")
        assert memory["name"] == "Sarah"

    def test_name_extraction_im(self):
        memory = create_memory()
        update_memory(memory, "I'm Alex")
        assert memory["name"] == "Alex"

    def test_name_extraction_call_me(self):
        memory = create_memory()
        update_memory(memory, "call me Dave")
        assert memory["name"] == "Dave"

    def test_name_capitalized(self):
        memory = create_memory()
        update_memory(memory, "my name is john")
        assert memory["name"] == "John"

    def test_no_name_in_input(self):
        memory = create_memory()
        update_memory(memory, "the weather is nice today")
        assert memory["name"] is None

    def test_false_positive_filtered(self):
        memory = create_memory()
        update_memory(memory, "I'm doing great")
        assert memory["name"] is None

    def test_false_positive_good(self):
        memory = create_memory()
        update_memory(memory, "I'm good")
        assert memory["name"] is None

    def test_favorite_color(self):
        memory = create_memory()
        update_memory(memory, "my favorite color is blue")
        assert memory["favorite_color"] == "Blue"

    def test_favourite_colour_british(self):
        memory = create_memory()
        update_memory(memory, "my favourite colour is green")
        assert memory["favorite_color"] == "Green"

    def test_conversation_count_increments(self):
        memory = create_memory()
        assert memory["conversation_count"] == 0
        update_memory(memory, "hello")
        assert memory["conversation_count"] == 1
        update_memory(memory, "how are you")
        assert memory["conversation_count"] == 2

    def test_name_overwrite(self):
        memory = create_memory()
        update_memory(memory, "my name is Alice")
        assert memory["name"] == "Alice"
        update_memory(memory, "call me Bob")
        assert memory["name"] == "Bob"


# ──────────────────────────────────────────────
# Tests for detect_sentiment()
# ──────────────────────────────────────────────

class TestDetectSentiment:
    """Tests for the mood/sentiment detection function."""

    def test_happy_good(self):
        assert detect_sentiment("I feel good") == "happy"

    def test_happy_great(self):
        assert detect_sentiment("That's great") == "happy"

    def test_happy_awesome(self):
        assert detect_sentiment("This is awesome and amazing") == "happy"

    def test_angry_bad(self):
        assert detect_sentiment("I feel bad") == "angry"

    def test_angry_sad(self):
        assert detect_sentiment("I am sad") == "angry"

    def test_angry_terrible(self):
        assert detect_sentiment("This is terrible") == "angry"

    def test_neutral(self):
        assert detect_sentiment("I went to the store") == "neutral"

    def test_neutral_empty(self):
        assert detect_sentiment("") == "neutral"

    def test_neutral_whitespace(self):
        assert detect_sentiment("   ") == "neutral"

    def test_mixed_sentiment_happy_wins(self):
        result = detect_sentiment("good great amazing but bad")
        assert result == "happy"

    def test_mixed_sentiment_angry_wins(self):
        result = detect_sentiment("good but sad terrible awful")
        assert result == "angry"

    def test_equal_sentiment_neutral(self):
        result = detect_sentiment("good bad")
        assert result == "neutral"


# ──────────────────────────────────────────────
# Tests for generate_response()
# ──────────────────────────────────────────────

class TestGenerateResponse:
    """Tests for the response generation function."""

    def test_greeting_response_is_string(self):
        memory = create_memory()
        response = generate_response("greeting", memory, "neutral")
        assert isinstance(response, str)
        assert len(response) > 0

    def test_greeting_with_name(self):
        memory = create_memory()
        memory["name"] = "Alice"
        response = generate_response("greeting", memory, "neutral")
        assert "Alice" in response

    def test_exit_response(self):
        memory = create_memory()
        response = generate_response("exit", memory, "neutral")
        assert isinstance(response, str)
        assert len(response) > 0

    def test_unknown_response(self):
        memory = create_memory()
        response = generate_response("unknown", memory, "neutral")
        assert isinstance(response, str)

    def test_joke_response(self):
        memory = create_memory()
        response = generate_response("joke", memory, "neutral")
        assert isinstance(response, str)
        assert len(response) > 0

    def test_help_response(self):
        memory = create_memory()
        response = generate_response("help", memory, "neutral")
        assert "can" in response.lower() or "do" in response.lower() or "chat" in response.lower()

    def test_ask_name_response(self):
        memory = create_memory()
        response = generate_response("ask_name", memory, "neutral")
        assert "mini" in response.lower() or "Mini" in response

    def test_response_with_happy_mood(self):
        memory = create_memory()
        response = generate_response("greeting", memory, "happy")
        assert isinstance(response, str)

    def test_response_with_angry_mood(self):
        memory = create_memory()
        response = generate_response("greeting", memory, "angry")
        assert isinstance(response, str)

    def test_thanks_response(self):
        memory = create_memory()
        response = generate_response("thanks", memory, "neutral")
        assert isinstance(response, str)

    def test_compliment_response(self):
        memory = create_memory()
        response = generate_response("compliment", memory, "neutral")
        assert isinstance(response, str)

    def test_status_with_name(self):
        memory = create_memory()
        memory["name"] = "Bob"
        response = generate_response("status", memory, "neutral")
        assert "Bob" in response


# ──────────────────────────────────────────────
# Tests for create_memory()
# ──────────────────────────────────────────────

class TestCreateMemory:
    """Tests for the memory initialization function."""

    def test_memory_is_dict(self):
        memory = create_memory()
        assert isinstance(memory, dict)

    def test_memory_has_name(self):
        memory = create_memory()
        assert "name" in memory
        assert memory["name"] is None

    def test_memory_has_conversation_count(self):
        memory = create_memory()
        assert "conversation_count" in memory
        assert memory["conversation_count"] == 0

    def test_memory_has_favorite_color(self):
        memory = create_memory()
        assert "favorite_color" in memory
        assert memory["favorite_color"] is None

    def test_memory_has_topics_discussed(self):
        memory = create_memory()
        assert "topics_discussed" in memory
        assert memory["topics_discussed"] == []
