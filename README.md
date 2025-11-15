# Auto Typer

A lightweight, human-like text typing automation tool for Windows. Auto Typer simulates realistic keystroke timing to automatically type text with natural delays and pauses—perfect for automating tedious typing tasks.

### Download for windows:

## ✨ Featureshttps://sourceforge.net/projects/auto-typer/



- **Human-Like Typing**: Simulates natural keystroke timing (150-500ms delays between characters)

- **Random Pauses**: Adds random pauses every 30-50 characters for realistic behavior

- **Multi-Mode Typing**:

  - Standard mode: Type with random delays

  - Single-line mode: Strip newlines and type as single line

  - Line-by-line mode: Preserve newlines for multi-line input```bash

- **Hotkey Support**: Quick access via keyboard shortcuts (Ctrl+6, Ctrl+7, Ctrl+8)  pip install pynput tk times pycopy-webbrowser

- **Browser Compatibility**: Supports `Shift+Enter` for browsers that disable Enter key

- **Modern UI**: Clean tkinter-based interface```

- **Modular Code**: Well-structured codebase for easy extension

OR

## 🚀 Quick Start

```bash

- Python 3.6+```

- Windows OS (for hotkey support)

```bash

### Installation  pip install pynput

```

1. **Clone the repository**

```bash```bash

git clone https://github.com/sahil6441/autotyper.git  pip install tk

cd autotyper```

```

```bash

2. **Install dependencies**  pip install times

```bash```

pip install -r requirements.txt

``````bash

  pip install pycopy-webbrowser

3. **Run the application**```

```bash

python auto_typer.py

```


## 📖 Usage

1. Launch the application
2. Paste or type text into the input box
3. Click a button or use a hotkey to start typing:
   - **Ctrl+6**: Type with 1-second delay (quick)
   - **Ctrl+7**: Type as single line with 1-second delay
   - **Ctrl+8**: Type line-by-line with 1-second delay

4. Switch to your target window (browser, text editor, etc.)
5. Text will be typed automatically with human-like timing

## ⚙️ Configuration

The `HumanLikeTyper` class in `src/typing_engine/typer.py` provides configuration options:

```python
from src.typing_engine.typer import HumanLikeTyper

typer = HumanLikeTyper()
typer.set_keystroke_delays(min_delay=0.15, max_delay=0.35)  # Adjust keystroke timing
typer.set_line_delays(min_delay=0.8, max_delay=1.5)  # Adjust line break timing
typer.set_pause_frequency(40)  # Random pause every N characters
typer.type_text("Your text here")
```

## 📁 Project Structure

```
autotyper/
├── auto_typer.py              # Main entry point
├── requirements.txt           # Python dependencies
├── LICENSE                    # License file
├── README.md                  # This file
├── QUICKSTART.md              # Detailed quick start guide
├── res/                       # Asset files
│   ├── icons.png
│   ├── button_1.png
│   ├── button_2.png
│   └── button_3.png
└── src/
    ├── __init__.py
    ├── ui/                    # UI components
    │   ├── __init__.py
    │   ├── canvas_setup.py    # Canvas and widget setup
    │   └── actions.py         # Button/hotkey action handlers
    ├── typing_engine/         # Core typing logic
    │   ├── __init__.py
    │   └── typer.py           # HumanLikeTyper class
    └── utils/                 # Utility functions
        ├── __init__.py
        ├── helpers.py         # Common helpers
        └── randomizer.py      # Text randomization
```

## 🔧 Development

### File Organization
- **`src/typing_engine/typer.py`**: Core typing engine—handles keystroke timing and newline logic
- **`src/ui/canvas_setup.py`**: UI element initialization
- **`src/ui/actions.py`**: Action handlers for buttons and hotkeys
- **`src/utils/`**: Reusable utilities (randomization, helpers)

### Adding New Features
To add a new typing mode:

1. Add a method to `TypingActions` class in `src/ui/actions.py`
2. Create a button in `auto_typer.py` that calls your method
3. Bind a hotkey if desired

## ⚠️ Important Notes

- **Admin Rights**: Some applications may require Admin privileges for keystroke injection
- **Focus**: Always ensure your target window has focus before starting to type
- **Shift+Enter**: By default, newlines are sent as Shift+Enter (works with most browser textareas). Use plain Enter if needed.

## 📝 License

This project is licensed under the MIT License. See `LICENSE` file for details.

## 👤 Author

**Swayamshree Thakur**
- GitHub: [@sahil6441](https://github.com/sahil6441)

## 🤝 Contributing

Contributions are welcome! Feel free to fork this repository and submit pull requests.

## 📄 Version

**v1.0.0** - Initial stable release with modular architecture
