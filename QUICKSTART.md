# Quick Start Guide# 🚀 Quick Start Guide - Auto Typer



Get Auto Typer up and running in **60 seconds**.## ⚡ Fastest Way to Start (30 seconds)



## Installation### Option A: Using PowerShell Script (Windows)

1. Right-click on **`install_and_run.ps1`** 

```bash2. Select **"Run with PowerShell"**

# 1. Clone repository3. If prompted about execution policy, press `Y` and Enter

git clone https://github.com/sahil6441/autotyper.git4. App will launch automatically!

cd autotyper

### Option B: Manual Command (PowerShell)

# 2. Install dependencies```powershell

pip install -r requirements.txtpip install -r requirements.txt

python auto_typer.py

# 3. Run the app```

python auto_typer.py

```---



## First Use## 📋 Detailed Steps



1. **Copy text** to your clipboard or type it in the text box### Step 1: Install Python (if not already installed)

2. **Click a button** or press a hotkey:- Download from: https://www.python.org/downloads/

   - **Button 1 / Ctrl+6** → Type with 1-second delay- **Important:** Check "Add Python to PATH" during installation

   - **Button 2 / Ctrl+7** → Type as single line- Restart your computer after installation

   - **Button 3 / Ctrl+8** → Type line by line

3. **Switch to target window** (browser, text editor, etc.)### Step 2: Open PowerShell in Project Folder

4. Text types automatically with natural delays- Right-click inside the project folder

- Select "Open PowerShell window here"

## Keyboard Shortcuts

### Step 3: Install Dependencies

| Hotkey  | Action           |```powershell

|---------|------------------|pip install pynput keyboard pillow

| Ctrl+6  | Quick type (1s delay) |```

| Ctrl+7  | Single line mode |

| Ctrl+8  | Line-by-line mode |### Step 4: Run the Application

```powershell

## Troubleshootingpython auto_typer.py

```

### "pynput not found"

```bash---

pip install pynput keyboard

```## 📦 Create an EXE File



### Typing not working### Quick Method (Recommended)

- Ensure **target window has focus** before hotkey```powershell

- Run as **Administrator** if neededpip install pyinstaller

- Check that the text box is not read-onlypyinstaller --onefile --windowed --icon=./res/icons.png --add-data "./res:res" auto_typer.py

```

### Hotkeys not responding

- Close and restart the application### After Creating EXE

- Check keyboard layout (English recommended)- Look in the **`dist`** folder

- You'll find **`auto_typer.exe`**

## Creating an EXE- Double-click to run anytime!

- Can be copied to Desktop or shared with others

Convert to standalone executable:

### Advanced: Single Standalone EXE (No Python Required)

```bash```powershell

pip install pyinstallerpyinstaller --onefile --windowed --icon=./res/icons.png --add-data "./res:res" --hidden-import=pynput --hidden-import=keyboard auto_typer.py

pyinstaller --onefile --windowed --icon=./res/icons.png --add-data "./res:res" auto_typer.py```

```

This creates a portable EXE that works on any Windows PC without Python installed.

Executable will be in `dist/auto_typer.exe`

---

## Need Help?

## 🎯 How to Use

See `README.md` for full documentation and configuration options.

1. **Paste your text** in the large text box
2. **Click in the target field** where you want to type (e.g., form field, text editor)
3. **Click a button** or **press a hotkey**:
   - **Click "Paste"** = 4-second wait, then types with 1 keystroke per 150-500ms
   - **Click "Single Line"** = Removes line breaks before typing
   - **Click "Line by Line"** = Types with line breaks preserved
   - **Ctrl+6** = Same as button (1-second wait)
   - **Ctrl+7** = Single line mode (1-second wait)
   - **Ctrl+8** = Line by line mode (1-second wait)

---

## ⚙️ Features

✅ **Human-like typing** - Random delays between keystrokes (150-500ms)
✅ **Natural line breaks** - 2-3 second delays between lines
✅ **Multiple input modes** - Single line, line-by-line, randomized
✅ **Global hotkeys** - Works while focused on any application
✅ **Configurable delays** - Easy to customize timing
✅ **GUI Interface** - User-friendly buttons and text box

---

## 🔧 Customization

### Change Keystroke Delay
Edit `auto_typer.py`, find this section:
```python
keystroke_delay = random.uniform(0.15, 0.5)  # Currently 150-500ms
```
Change the numbers:
- `0.15` = minimum delay (150ms)
- `0.5` = maximum delay (500ms)

Example for 100-300ms:
```python
keystroke_delay = random.uniform(0.1, 0.3)
```

### Change Line Break Delay
Find this section:
```python
line_delay = random.uniform(2.0, 3.0)  # Currently 2-3 seconds
```

Example for 1-2 seconds:
```python
line_delay = random.uniform(1.0, 2.0)
```

---

## ❌ Troubleshooting

| Issue | Solution |
|-------|----------|
| "pip is not recognized" | Python not in PATH. Reinstall Python and check "Add to PATH" |
| Module not found error | Run `pip install -r requirements.txt` |
| Hotkeys not working | App must be focused on a text field; Try running as Administrator |
| EXE crashes immediately | Run `python auto_typer.py` first to verify it works |
| Missing images/icons | Make sure `res` folder is in the same directory |

---

## 📂 File Structure
```
autotyper/
├── auto_typer.py          ← Main application
├── install_and_run.ps1    ← Quick start script
├── requirements.txt       ← Dependencies list
├── RUN_GUIDE.md          ← Detailed guide
├── README.md             ← Project info
├── res/                  ← Images and icons folder
└── dist/                 ← EXE files go here (after building)
```

---

## 💡 Tips

- **For forms/typing tests:** Use "Paste" button for most natural typing
- **For code:** Use "Line by Line" to preserve formatting
- **To avoid detection:** Human-like typing is active by default
- **Fastest setup:** Just run `install_and_run.ps1`

---

## 🎓 Example Use Cases

1. **Typing Tests/Speed Tests:** Type naturally without appearing robotic
2. **Form Filling:** Auto-fill long forms with human-like speed
3. **Code Testing:** Type code snippets at realistic speed
4. **Data Entry:** Automate repetitive typing tasks
5. **Training:** Learn typing patterns

---

**Need help?** Check the error messages or consult `RUN_GUIDE.md` for more detailed information.
