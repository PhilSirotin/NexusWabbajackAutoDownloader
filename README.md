<div align="center">

# ⚡ Nexus Auto Clicker

**A lightweight Wabbajack helper that finds and clicks the download button for you.**

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Platforms](https://img.shields.io/badge/platform-Windows%20%7C%20macOS-555)

</div>

---

## ✨ What it does

Nexus Auto Clicker checks your screen for either of the download-button images included in `Autoloader/`. When it finds a match, it clicks the button and continues checking.

- 🖼️ Recognizes the light and dark button images
- 🖱️ Clicks the center of a detected button
- ⏹️ Press **Q** to stop
- ⏱️ Waits three seconds on startup so you can switch to Wabbajack

This is an unofficial helper and is not affiliated with Nexus Mods or Wabbajack. Keep the Wabbajack window visible while the script runs.

## 📦 Install Python

Python itself is required before installing the script's libraries.

### Windows

1. Download Python 3 from [python.org/downloads/windows](https://www.python.org/downloads/windows/).
2. Run the installer and **check “Add Python to PATH”** on the first screen.
3. Click **Install Now**.
4. Open PowerShell and check the installation:

   ```powershell
   py --version
   ```

### macOS

1. Download the macOS installer from [python.org/downloads/macos](https://www.python.org/downloads/macos/).
2. Open the downloaded `.pkg` file and complete the installation.
3. Open Terminal and check the installation:

   ```bash
   python3 --version
   ```

## 🚀 Install and run

First, get the project from GitHub: use **Code → Download ZIP** and extract it, or clone it with Git. If cloning, replace `<your-username>` with the repository owner's GitHub username:

```bash
git clone https://github.com/<your-username>/NexusAutoClicker.git
cd NexusAutoClicker
```

Open PowerShell (Windows) or Terminal (macOS) in the project folder.

### Windows

Create and activate an isolated Python environment, then install **all required libraries**:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install pyautogui pynput opencv-python pillow
```

If PowerShell refuses to activate the environment, allow activation for this window and retry:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Start the program:

```powershell
cd Autoloader
python wabbajack_auto.py
```

### macOS

Create and activate an isolated Python environment, then install **all required libraries**:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install pyautogui pynput opencv-python pillow
```

Start the program:

```bash
cd Autoloader
python wabbajack_auto.py
```

> **Already downloaded the project?** Skip the `git clone` commands and open your terminal in the extracted project folder before running the setup commands.

## 🔐 macOS permissions

macOS may require permission for screen capture and input control. If the script cannot see the screen or click:

1. Open **System Settings → Privacy & Security → Accessibility** and allow your terminal app (usually Terminal).
2. In **Privacy & Security**, allow the terminal app under **Screen Recording** or **Screen & System Audio Recording**.
3. Quit and reopen the terminal app.

Settings names can vary by macOS version. Grant only permissions you are comfortable with.

## 🎛️ Files and configuration

```text
Autoloader/
├── black-button-download.png   # Dark button reference
├── white-button-download.png   # Light button reference
└── wabbajack_auto.py           # Main script
```

The script searches for both images with a match confidence of `0.8`. To tune detection or timing, edit `IMAGE_PATHS`, `confidence=0.8`, or the waits in `Autoloader/wabbajack_auto.py`.

## 🛠️ Troubleshooting

- **“No module named pynput” (or another module):** Activate `.venv` and run the full install command again: `python -m pip install pyautogui pynput opencv-python pillow`.
- **The button is not detected:** Keep Wabbajack visible and make sure the displayed button matches one of the supplied PNG images.
- **It clicks the wrong place:** Press **Q** to stop. Avoid using reference images that include similar buttons or extra surrounding UI.
- **Permission errors on macOS:** Follow the permission steps above, then restart Terminal.
- **Stop the script:** Press **Q**. You can also press **Ctrl+C** in the terminal.

## ⚠️ Safety

The script controls your mouse. Watch it while running and stop it if it behaves unexpectedly. PyAutoGUI's corner-of-screen fail-safe is enabled by default.

## 📄 License

No license is currently specified. Standard copyright rules apply unless the repository owner adds a license.
