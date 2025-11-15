"""
Auto Typer - Main GUI Application Module

This is the entry point for the Auto Typer GUI application. It initializes
the tkinter window, sets up UI components, and binds hotkeys for typing automation.
"""

import tkinter as tk
import keyboard as kb
from pathlib import Path

# Import UI and action components from local modules
from .ui.canvas_setup import setup_canvas, setup_text_entry, add_button, add_text_label
from .ui.actions import TypingActions
from .utils.helpers import open_url


def main():
    """
    Initialize and run the Auto Typer GUI application.
    
    This function:
    1. Creates the main tkinter window
    2. Sets up the canvas and UI elements
    3. Initializes the text entry widget
    4. Creates action handlers for typing operations
    5. Binds hotkeys for quick access
    6. Displays the window and starts the event loop
    """
    
    # ========== Window Setup ==========
    
    root = tk.Tk()
    root.title("Auto Typer")
    root.geometry("600x400")
    root.resizable(0, 0)  # Prevent window resizing
    root.configure(bg="#FFFFFF")  # White background
    
    # ========== Icon Setup ==========
    
    # Load and set window icon (gracefully handle missing icon)
    try:
        # Resolve icon path relative to parent of current module
        icon_path = Path(__file__).parent.parent / "res" / "icons.png"
        photo = tk.PhotoImage(file=str(icon_path))
        root.iconphoto(False, photo)
    except Exception as e:
        print(f"Warning: Could not load icon: {e}")
    
    # ========== UI Setup ==========
    
    # Create main canvas for UI layout
    canvas = setup_canvas(root)
    
    # Create text entry widget for user input
    entry = setup_text_entry(root, canvas)
    
    # Initialize action handler to manage user interactions
    actions = TypingActions(entry)
    
    # ========== Button Setup ==========
    
    # Button 1: Paste (default typing with 1-second delay)
    # Hotkey: Ctrl+6
    add_button(
        canvas,
        button_num=1,
        image_file="button_1.png",
        command=actions.paste_with_delay,
        x=246.0,
        y=324.0,
        width=95.0,
        height=35.0
    )
    # Bind hotkey for quick access without clicking button
    kb.add_hotkey('ctrl+6', actions.paste_with_delay, args=(True,))
    
    # Button 2: Single Line (remove newlines, type as single line)
    # Hotkey: Ctrl+7
    add_button(
        canvas,
        button_num=2,
        image_file="button_2.png",
        command=actions.type_single_line,
        x=362.0,
        y=323.0,
        width=95.0,
        height=37.30769348144531
    )
    # Bind hotkey for quick access
    kb.add_hotkey('ctrl+7', actions.type_single_line, args=(True,))
    
    # Button 3: Line by Line (preserve newlines, type with pauses)
    # Hotkey: Ctrl+8
    add_button(
        canvas,
        button_num=3,
        image_file="button_3.png",
        command=actions.type_line_by_line,
        x=474.0,
        y=324.0,
        width=113.0,
        height=35.0
    )
    # Bind hotkey for quick access
    kb.add_hotkey('ctrl+8', actions.type_line_by_line, args=(True,))
    
    # ========== Text Labels ==========
    
    # Version label (bottom left)
    add_text_label(canvas, 6.0, 389.0, "Version: 1.0.0", font=("Microsoft Himalaya", 15 * -1))
    
    # App credit (bottom right)
    add_text_label(canvas, 440.0, 388.0, "Auto Typer", font=("Microsoft Himalaya", 15 * -1))
    
    # Hotkey labels (help text above buttons)
    add_text_label(canvas, 279.0, 360.0, "ctrl+6", font=("Inter Regular", 10 * -1))
    add_text_label(canvas, 396.0, 360.0, "ctrl+7", font=("Inter Regular", 10 * -1))
    add_text_label(canvas, 510.0, 360.0, "ctrl+8", font=("Inter Regular", 10 * -1))
    
    # ========== GitHub Link ==========
    
    # Create clickable GitHub link label
    lbl = tk.Label(
        root,
        text="Github",
        fg='red',
        bg="white",
        highlightthickness=2,
        highlightbackground="red",
        font=('', 20, 'bold')
    )
    lbl.place(x=50, y=320)
    
    # Bind click handler to open GitHub repository
    lbl.bind(
        "<Button>",
        lambda e: open_url("https://github.com/sahil6441/autotyper")
    )
    
    # ========== Window Settings ==========
    
    # Keep window on top of other windows
    root.attributes('-topmost', True)
    
    # ========== Start Event Loop ==========
    
    # Start the tkinter event loop (blocks until window is closed)
    root.mainloop()


if __name__ == "__main__":
    main()
