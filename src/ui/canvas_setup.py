"""
Canvas and UI Element Setup Module

Provides helper functions to initialize tkinter UI components such as:
- Canvas setup and configuration
- Text entry widget creation
- Button creation with images
- Text label creation

This module handles all UI element initialization and asset path resolution.
"""

import tkinter as tk
from pathlib import Path

# Resolve the assets directory (res/) relative to project root
# __file__ is in src/ui/canvas_setup.py, so parent.parent.parent goes to root
ASSETS_PATH = Path(__file__).parent.parent.parent / "res"


def relative_to_assets(path: str) -> Path:
    """
    Resolve an asset path relative to the res folder.
    
    Args:
        path (str): Relative path to asset file (e.g., "button_1.png")
    
    Returns:
        Path: Full path to the asset file
    
    Example:
        >>> relative_to_assets("button_1.png")
        PosixPath('/path/to/res/button_1.png')
    """
    return ASSETS_PATH / Path(path)


def setup_canvas(root):
    """
    Create and configure the main canvas for UI layout.
    
    The canvas is used as the container for all UI elements including
    background images, buttons, and text labels.
    
    Args:
        root (tk.Tk): Root tkinter window
    
    Returns:
        tk.Canvas: Configured canvas widget ready for UI elements
    """
    # Create canvas with specified dimensions and styling
    canvas = tk.Canvas(
        root,
        bg="#FFFFFF",        # White background
        height=400,          # Height in pixels
        width=600,           # Width in pixels
        bd=0,                # No border
        highlightthickness=0,  # No highlight border
        relief="ridge"       # Ridge relief style
    )
    # Position canvas at origin (0, 0) to fill window
    canvas.place(x=0, y=0)
    return canvas


def setup_text_entry(root, canvas):
    """
    Create and configure the text entry widget.
    
    Sets up a Text widget for user input with a background image.
    The widget displays the background image and allows users to type
    or paste text that will be typed out by the Auto Typer.
    
    Args:
        root (tk.Tk): Root window
        canvas (tk.Canvas): Canvas widget to place elements on
    
    Returns:
        tk.Text: Configured text widget for user input
    """
    # Load entry background image
    entry_image = tk.PhotoImage(file=relative_to_assets("entry_1.png"))
    # Place background image on canvas
    canvas.create_image(300.5, 154.0, image=entry_image)
    # Keep reference to prevent garbage collection
    canvas.entry_image_ref = entry_image

    # Create Text widget for input
    entry = tk.Text(
        bd=0,                    # No border
        bg="#E6F0FF",            # Light blue background
        highlightthickness=0     # No highlight
    )
    # Position text widget on canvas
    entry.place(
        x=19.0,
        y=6.0,
        width=563.0,
        height=294.0
    )

    return entry


def add_button(canvas, button_num, image_file, command, x, y, width, height):
    """
    Add a button to the canvas with an image and command handler.
    
    Creates a button with a custom image and associates it with a
    callback function. Maintains image reference to prevent garbage collection.
    
    Args:
        canvas (tk.Canvas): Canvas widget to add button to
        button_num (int): Button number (for reference tracking)
        image_file (str): Path to button image (relative to assets)
        command (callable): Function to call on button press
        x (float): X position on canvas
        y (float): Y position on canvas
        width (float): Button width in pixels
        height (float): Button height in pixels
    
    Returns:
        tk.Button: Configured button widget
    """
    # Load button image from assets
    button_image = tk.PhotoImage(file=relative_to_assets(image_file))
    
    # Create button with image and command
    button = tk.Button(
        canvas,
        image=button_image,
        borderwidth=0,               # No border
        highlightthickness=0,        # No highlight
        command=command,             # Callback function
        relief="flat"                # Flat button style
    )
    # Position button on canvas
    button.place(x=x, y=y, width=width, height=height)

    # Store image reference to prevent garbage collection
    # (tkinter doesn't keep references by default)
    setattr(canvas, f'button_image_{button_num}', button_image)
    setattr(canvas, f'button_{button_num}', button)

    return button


def add_text_label(canvas, x, y, text, font=("Microsoft Himalaya", 15), fill="#000000"):
    """
    Add a text label to the canvas.
    
    Creates and places a text label at specified coordinates with
    customizable font and color.
    
    Args:
        canvas (tk.Canvas): Canvas widget to add label to
        x (float): X position on canvas
        y (float): Y position on canvas
        text (str): Text to display
        font (tuple): Font configuration as (name, size)
                      Negative size means height in pixels
        fill (str): Text color as hex color code
    
    Returns:
        int: Canvas text item ID (for future reference)
    """
    return canvas.create_text(
        x, y,
        anchor="nw",     # Anchor at northwest (top-left)
        text=text,
        fill=fill,       # Text color
        font=font
    )
