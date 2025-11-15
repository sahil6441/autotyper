"""
UI Action Handlers Module

Provides the TypingActions class that handles all user interactions
triggered by button clicks or hotkey presses. Each method corresponds
to a typing mode or action.

This module bridges the UI layer with the typing engine layer.
"""

import re
import tkinter as tk
from ..typing_engine.typer import HumanLikeTyper
from ..utils.helpers import delay_before_type, delay_short
from ..utils.randomizer import randomize_case


class TypingActions:
    """
    Handler class for all typing actions triggered by UI interactions.
    
    This class manages the text entry widget and coordinates typing operations
    with the HumanLikeTyper engine. Each method represents a different typing
    mode or action that users can trigger via buttons or hotkeys.
    """

    def __init__(self, text_widget):
        """
        Initialize action handler.
        
        Args:
            text_widget (tk.Text): Text entry widget containing user input
        """
        # Store reference to text widget for reading input
        self.entry = text_widget
        # Initialize typing engine with default configuration
        self.typer = HumanLikeTyper()

    def paste_with_delay(self, short_delay=False):
        """
        Type text from entry with delay before typing starts.
        
        This is the standard typing mode that preserves all content including
        newlines and formatting, with realistic human-like delays between
        keystrokes.
        
        Args:
            short_delay (bool): If True, use 1 second delay; else 4 seconds
        """
        # Extract all text from the text widget
        text = self.entry.get(1.0, tk.END + "-1c")
        if not text:
            # Do nothing if text box is empty
            return

        # Wait before typing (allows user to switch windows)
        if short_delay:
            delay_short(1)
        else:
            delay_before_type(4)
        
        # Start typing with human-like delays
        self.typer.type_text(text)

    def type_line_by_line(self, short_delay=False):
        """
        Type text line by line preserving line breaks but removing tabs.
        
        This mode removes tabs (indentation) but preserves newlines, causing
        the typer to pause at each line break before continuing.
        
        Args:
            short_delay (bool): If True, use 1 second delay; else 4 seconds
        """
        # Extract text from text widget
        text = self.entry.get(1.0, tk.END + "-1c")
        # Remove tab characters but keep newlines
        text = re.sub(r'\t', '', text)

        if not text:
            return

        # Wait before typing
        if short_delay:
            delay_short(1)
        else:
            delay_before_type(4)
        
        # Type with preserved line breaks (will use Shift+Enter for newlines)
        self.typer.type_text(text)

    def type_single_line(self, short_delay=False):
        """
        Type text as a single line removing newlines and tabs.
        
        This mode strips all newline characters and tabs, converting
        multi-line input into a single continuous line.
        
        Args:
            short_delay (bool): If True, use 1 second delay; else 4 seconds
        """
        # Extract text from text widget
        text = self.entry.get(1.0, tk.END + "-1c")
        # Remove all newline characters to create single line
        text = re.sub(r'\n', '', text)

        if not text:
            return

        # Wait before typing
        if short_delay:
            delay_short(1)
        else:
            delay_before_type(4)
        
        # Type as continuous single line
        self.typer.type_text(text)

    def paste_with_random_case(self, short_delay=False):
        """
        Type text with randomized character case for each letter.
        
        This mode randomly toggles the case of alphabetic characters,
        useful for testing case-insensitive systems.
        
        Args:
            short_delay (bool): If True, use 1 second delay; else 4 seconds
        """
        # Extract text and apply case randomization
        text = self.entry.get(1.0, tk.END + "-1c")
        text = randomize_case(text)

        if not text:
            return

        # Wait before typing
        if short_delay:
            delay_short(1)
        else:
            delay_before_type(4)
        
        # Type with randomized case
        self.typer.type_text(text)

    def set_use_shift_enter(self, use_shift_enter=True):
        """
        Configure whether to use Shift+Enter for newlines.
        
        Some browsers and web applications block the plain Enter key
        but accept Shift+Enter for line breaks. This method allows
        configuration of this behavior.
        
        Args:
            use_shift_enter (bool): If True, use Shift+Enter; else plain Enter
        """
        # Store preference to use when typing
        self.typer.use_shift_enter = use_shift_enter

    def type_text_direct(self, text):
        """
        Type arbitrary text directly (primarily used by hotkeys).
        
        This method allows typing text that isn't from the entry widget,
        useful for hotkey-based operations.
        
        Args:
            text (str): Text to type
        """
        self.typer.type_text(text)
