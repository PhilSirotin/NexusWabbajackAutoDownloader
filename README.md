# Nexus Auto Clicker

A small Python desktop automation script for **Wabbajack**. It looks for the supplied “slow download” button image on your screen and clicks it when found. This can help keep a Wabbajack download moving when the slow-download option needs to be selected repeatedly.

> This is a simple screen-based helper, not an official Nexus Mods or Wabbajack tool. Keep the Wabbajack window visible and make sure the reference image matches your interface.

## How it works

The script repeatedly searches the screen for `Autoloader/slow_download.png`. When it finds a match, it clicks the center of the image and waits four seconds before searching again. If it does not find the image, it checks again after a short pause.

## Requirements

- Python 3.9 or newer
- A desktop environment (the script uses screen capture and mouse/keyboard input)
- The Python packages `pyautogui`, `keyboard`, and `opencv-python`

## Installation

Clone the repository and enter the project directory:

```bash
git clone https://github.com/<your-username>/NexusAutoClicker.git
cd NexusAutoClicker
```

Create and activate a virtual environment (recommended):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows, activate it with:

```powershell
.venv\Scripts\activate
```

Install the dependencies:

```bash
python -m pip install pyautogui keyboard opencv-python
```

## Run

Run the script from the `Autoloader` directory so its relative image path resolves correctly:

```bash
cd Autoloader
python wabbajack_auto.py
```

The script waits three seconds before starting, giving you time to switch to Wabbajack. To stop it, **hold `Q`**.

## Configuration

- **Button image:** Replace `Autoloader/slow_download.png` with a screenshot of the button as it appears on your screen. Keep the filename unchanged.
- **Match confidence:** The script currently uses `confidence=0.8` in `Autoloader/wabbajack_auto.py`. Lower it if the button is not detected reliably; higher values reduce false matches.
- **Click delay:** The script waits four seconds after a successful click. Adjust the `time.sleep(4)` value if needed.

## Platform notes

`pyautogui` may require screen-recording/accessibility permissions on macOS and accessibility or display permissions on Linux. The `keyboard` package can also require elevated permissions on some Linux setups. Grant only the permissions you are comfortable with.

## Safety

This program controls your mouse and keyboard. Use it only while you can see what it is doing, and stop it with `Q` if it clicks unexpectedly. PyAutoGUI also provides a corner-of-screen fail-safe by default.

## Repository layout

```text
Autoloader/
├── slow_download.png      # Reference image used for screen matching
└── wabbajack_auto.py      # Auto-clicker
README.md
```

## License

No license is currently specified. Unless a license is added, the default copyright rules apply; ask the repository owner before redistributing or reusing the code.
