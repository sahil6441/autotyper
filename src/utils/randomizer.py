"""
Text Randomization Utilities Module

Provides functions to randomly transform text in various ways:
- Case randomization (test case-insensitive systems)
- Word shuffling (scramble word order)
- Character shuffling (scramble characters within words)
- Text reversal (reverse entire text)

These utilities are useful for testing and obfuscation purposes.
"""

import random


def randomize_case(text):
    """
    Randomly toggle case of alphabetic characters.
    
    Each letter has a 50% chance of being uppercase and 50% chance
    of being lowercase. Non-alphabetic characters are unchanged.
    
    Useful for testing case-insensitive systems.
    
    Args:
        text (str): Input text
    
    Returns:
        str: Text with randomly toggled case
    
    Example:
        randomize_case("Hello World")  # Might return "hELLo wORLD"
    """
    return ''.join(
        random.choice([char.upper(), char.lower()]) if char.isalpha() else char
        for char in text
    )


def shuffle_words(text):
    """
    Shuffle the order of words in text.
    
    Splits text by spaces, randomizes word order, and rejoins with spaces.
    Useful for randomization testing.
    
    Args:
        text (str): Input text
    
    Returns:
        str: Text with shuffled word order
    
    Example:
        shuffle_words("one two three")  # Might return "three one two"
    """
    words = text.split()
    random.shuffle(words)
    return ' '.join(words)


def shuffle_chars_per_word(text):
    """
    Shuffle characters within each word while preserving spaces.
    
    Splits by spaces, shuffles characters in each word independently,
    then rejoins with spaces.
    
    Args:
        text (str): Input text
    
    Returns:
        str: Text with shuffled characters per word
    
    Example:
        shuffle_chars_per_word("hello world")  # Might return "ellho owrld"
    """
    parts = text.split(' ')
    shuffled_parts = [
        ''.join(random.sample(part, len(part))) if part else part
        for part in parts
    ]
    return ' '.join(shuffled_parts)


def reverse_text(text):
    """
    Reverse the entire text string.
    
    Returns text with characters in reverse order.
    
    Args:
        text (str): Input text
    
    Returns:
        str: Reversed text
    
    Example:
        reverse_text("hello")  # Returns "olleh"
    """
    return text[::-1]
