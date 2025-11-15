"""
Human-Like Typing Engine Module

Provides the HumanLikeTyper class that simulates realistic human typing
behavior by injecting delays between keystrokes and adding random pauses.

This module is the core typing logic that handles:
- Keystroke-by-keystroke typing with delays
- Newline handling (with Shift+Enter support for browsers)
- Random pauses for realistic behavior
- Configurable timing parameters
"""

import random
import time
from pynput.keyboard import Controller, Key


class HumanLikeTyper:
    """
    Simulates human-like typing behavior with realistic delays.
    
    This class types text character-by-character with:
    - Random delays between keystrokes (to simulate natural typing)
    - Random pauses at intervals (to simulate thinking)
    - Longer delays for line breaks
    - Support for Shift+Enter (for browsers that disable Enter key)
    
    Attributes:
        keyboard (pynput.keyboard.Controller): Low-level keyboard controller
        min_keystroke_delay (float): Minimum delay between keys (seconds)
        max_keystroke_delay (float): Maximum delay between keys (seconds)
        min_pause_delay (float): Minimum pause delay (seconds)
        max_pause_delay (float): Maximum pause delay (seconds)
        min_line_delay (float): Minimum delay after newline (seconds)
        max_line_delay (float): Maximum delay after newline (seconds)
        pause_frequency (int): How many characters before random pause
    """

    def __init__(self):
        """Initialize the typer with keyboard controller and default timings."""
        # Controller from pynput allows low-level keyboard access
        self.keyboard = Controller()
        
        # ========== Keystroke Timing (Normal Keys) ==========
        # Regular keystroke delays to simulate natural typing (150-400ms)
        self.min_keystroke_delay = 0.2      # 200ms minimum
        self.max_keystroke_delay = 0.4      # 400ms maximum
        
        # ========== Pause Timing (Random Pauses) ==========
        # Longer pauses to simulate thinking/pausing
        self.min_pause_delay = 0.6          # 600ms minimum pause
        self.max_pause_delay = 2.0          # 2 second maximum pause
        self.pause_frequency = random.randint(30, 50)  # Pause every 30-50 chars
        
        # ========== Line Break Timing ==========
        # Longer delays when switching lines
        self.min_line_delay = 1.0           # 1 second minimum
        self.max_line_delay = 2.0           # 2 second maximum

    def type_text(self, text, use_shift_enter=True):
        """
        Type text with human-like delays and random pauses.
        
        This is the main typing method. It iterates through each character
        and types it with:
        - Regular keystroke delays for normal characters
        - Longer delays for line breaks
        - Random pauses at intervals for realism
        
        Args:
            text (str): Text to type
            use_shift_enter (bool): If True, use Shift+Enter for newlines.
                                   If False, use plain Enter key.
                                   Default True for browser compatibility.
        """
        # Initialize pause counter with random starting point
        target_pause = self.pause_frequency
        char_count = 0

        # Type each character with appropriate delays
        for char in text:
            if char == '\n':
                # ========== Handle Newline ==========
                self._type_newline(use_shift_enter)
                # Add longer delay after line break
                line_delay = random.uniform(self.min_line_delay, self.max_line_delay)
                time.sleep(line_delay)
            else:
                # ========== Handle Regular Character ==========
                # Type the character
                self.keyboard.type(char)
                
                # Calculate keystroke delay
                keystroke_delay = random.uniform(
                    self.min_keystroke_delay,
                    self.max_keystroke_delay
                )

                # Insert random pause at intervals
                if char_count == target_pause:
                    # This is a pause point - use longer delay
                    keystroke_delay = random.uniform(
                        self.min_pause_delay,
                        self.max_pause_delay
                    )
                    # Randomize next pause point
                    target_pause = random.randint(30, 50)

                time.sleep(keystroke_delay)

            # Increment character counter
            char_count += 1

    def _type_newline(self, use_shift_enter=True):
        """
        Type a newline character using appropriate key combination.
        
        Some browser textareas disable the plain Enter key. This method
        handles that by using Shift+Enter as an alternative with a
        fallback to plain Enter if needed.
        
        Args:
            use_shift_enter (bool): If True, use Shift+Enter; else plain Enter.
        """
        if use_shift_enter:
            try:
                # ========== Shift+Enter Method (Browser Compatible) ==========
                # Press Shift key
                self.keyboard.press(Key.shift)
                # Press Enter key while Shift is held
                self.keyboard.press(Key.enter)
                # Release keys
                self.keyboard.release(Key.enter)
                self.keyboard.release(Key.shift)
            except Exception:
                # ========== Fallback: Plain Enter ==========
                # If low-level key events fail, try plain typing
                self.keyboard.type('\n')
        else:
            # ========== Plain Enter Method ==========
            # User specifically requested plain Enter
            self.keyboard.type('\n')

    def set_keystroke_delays(self, min_delay=0.2, max_delay=0.4):
        """
        Configure keystroke delay range for normal key presses.
        
        Higher delays = slower typing (more human-like)
        Lower delays = faster typing (less human-like)
        
        Args:
            min_delay (float): Minimum delay in seconds (default: 0.2)
            max_delay (float): Maximum delay in seconds (default: 0.4)
        
        Example:
            typer.set_keystroke_delays(0.1, 0.2)  # Fast typing
            typer.set_keystroke_delays(0.5, 1.0)  # Slow typing
        """
        self.min_keystroke_delay = min_delay
        self.max_keystroke_delay = max_delay

    def set_line_delays(self, min_delay=1.0, max_delay=2.0):
        """
        Configure line break delay range.
        
        Longer delays at line breaks simulate the user taking time
        to move to the next line.
        
        Args:
            min_delay (float): Minimum delay in seconds (default: 1.0)
            max_delay (float): Maximum delay in seconds (default: 2.0)
        
        Example:
            typer.set_line_delays(0.5, 1.0)   # Faster between lines
            typer.set_line_delays(2.0, 3.0)   # Slower between lines
        """
        self.min_line_delay = min_delay
        self.max_line_delay = max_delay

    def set_pause_frequency(self, frequency):
        """
        Configure random pause frequency.
        
        Controls how often random pauses occur. A pause happens every
        N characters typed.
        
        Args:
            frequency (int): Pause after every N characters
                            (default: 30-50 random)
        
        Example:
            typer.set_pause_frequency(40)   # Pause every 40 chars
            typer.set_pause_frequency(100)  # Fewer pauses
        """
        self.pause_frequency = frequency
