"""
Helper Utilities Module

Provides common utility functions for:
- URL opening (for GitHub link)
- Delay management (to give user time to switch windows)

These are simple wrappers around common operations.
"""

import time
import webbrowser


def open_url(url):
    """
    Open a URL in the default web browser.
    
    Used to open the GitHub repository link when user clicks
    the GitHub label in the UI.
    
    Args:
        url (str): URL to open (http or https)
    
    Example:
        open_url("https://github.com/sahil6441/autotyper")
    """
    webbrowser.open_new_tab(url)


def delay_before_type(seconds=4):
    """
    Wait before typing begins (standard delay).
    
    Gives user time to focus the target window before typing
    starts. Default is 4 seconds.
    
    Args:
        seconds (int): Delay in seconds (default: 4)
    
    Example:
        delay_before_type()   # 4 second delay
        delay_before_type(2)  # 2 second delay
    """
    time.sleep(seconds)


def delay_short(seconds=1):
    """
    Wait before typing begins (short delay).
    
    Shorter delay used by hotkeys for quick operations.
    Default is 1 second.
    
    Args:
        seconds (int): Delay in seconds (default: 1)
    
    Example:
        delay_short()   # 1 second delay
        delay_short(2)  # 2 second delay
    """
    time.sleep(seconds)
