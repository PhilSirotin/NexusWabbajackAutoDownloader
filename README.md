# Nexus Auto Clicker

A small Python utility for automating one repetitive action in Wabbajack: it searches the screen for the supplied **slow download** button image and clicks it when it appears.

The script is unofficial and is not affiliated with Nexus Mods or Wabbajack. Keep the Wabbajack window visible while it runs.

## What you need

- A Windows PC or Mac
- Python 3.9 or newer
- This repository's files, including `Autoloader/slow_download.png`
- Internet access during setup to install the Python packages

## Windows setup

### 1. Install Python

1. Download Python 3 from [python.org/downloads/windows](https://www.python.org/downloads/windows/).
2. Run the installer.
3. On the first installer screen, check **Add Python to PATH**, then select **Install Now**.
4. Open PowerShell and verify the installation:

   ```powershell
   py --version
   ```

   If `py` is not recognized, reopen PowerShell. If it is still unavailable, rerun the Python installer and enable **Add Python to PATH**.

### 2. Download the project

Either download the repository as a ZIP from GitHub and extract it, or clone it with Git:

```powershell
git clone https://github.com/<your-username>/NexusAutoClicker.git
cd NexusAutoClicker
```

Replace `<your-username>` with the GitHub account or organization that owns the repository. If you downloaded a ZIP, open PowerShell in the extracted `NexusAutoClicker` folder instead.

### 3. Install dependencies

Run these commands in PowerShell from the project folder:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install pyautogui keyboard opencv-python
```

If PowerShell blocks virtual-environment activation, run this once for the current PowerShell window, then activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 4. Start the auto-clicker

```powershell
cd Autoloader
python wabbajack_auto.py
```

The script waits three seconds before searching, so you can switch to Wabbajack. **Hold `Q` to stop it.**

## macOS setup

### 1. Install Python

1. Download the latest Python 3 installer for macOS from [python.org/downloads/macos](https://www.python.org/downloads/macos/).
2. Open the downloaded `.pkg` file and follow the installer steps.
3. Open Terminal and verify Python is available:

   ```bash
   python3 --version
   ```

### 2. Download the project

Either download the repository as a ZIP from GitHub and extract it, or clone it with Git:

```bash
git clone https://github.com/<your-username>/NexusAutoClicker.git
cd NexusAutoClicker
```

Replace `<your-username>` with the GitHub account or organization that owns the repository. If you downloaded a ZIP, use `cd` to enter the extracted `NexusAutoClicker` folder instead.

### 3. Install dependencies

Run these commands in Terminal from the project folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install pyautogui keyboard opencv-python
```

### 4. Allow macOS permissions

macOS may prevent apps from taking screenshots or controlling the mouse and keyboard until you grant permission:

1. Open **System Settings → Privacy & Security → Accessibility** and allow the app you use to run the script (usually Terminal).
2. Open **System Settings → Privacy & Security → Screen & System Audio Recording** (or **Screen Recording** on some macOS versions) and allow that same app.
3. Quit and reopen Terminal after changing permissions.

The exact settings names can vary between macOS versions. Only grant permissions you are comfortable with.

### 5. Start the auto-clicker

```bash
cd Autoloader
python wabbajack_auto.py
```

The script waits three seconds before searching, so you can switch to Wabbajack. **Hold `Q` to stop it.**

## How it works

The script repeatedly searches the screen for `slow_download.png`. When it finds a match, it clicks the center of that image and waits four seconds before searching again. When no match is found, it checks again after a short pause.

## Troubleshooting and settings

- **The button is not detected:** Make sure Wabbajack is visible and the button looks like `Autoloader/slow_download.png`. You can replace that image with a suitable screenshot, keeping the same filename.
- **Wrong area is clicked:** Stop the script by holding `Q` and check that the reference image only shows the intended button.
- **Adjust detection sensitivity:** In `Autoloader/wabbajack_auto.py`, change `confidence=0.8`. A lower value is more permissive and may cause false matches.
- **Adjust the pause after clicking:** Change `time.sleep(4)` in `Autoloader/wabbajack_auto.py`.
- **Permission or keyboard errors:** On macOS, check the permissions above. On Windows, try running the script from a regular PowerShell window and make sure the virtual environment is activated.

## Safety

This program controls your mouse and keyboard. Keep it visible and stop it if it behaves unexpectedly. PyAutoGUI's corner-of-screen fail-safe is enabled by default.

## Project files

```text
Autoloader/
├── slow_download.png      # Reference image used for screen matching
└── wabbajack_auto.py      # Auto-clicker script
README.md
```

## License

No license is currently specified. Unless the repository owner adds one, standard copyright rules apply.
