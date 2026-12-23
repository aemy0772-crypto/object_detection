# Real-Time Object Detection

A desktop app that detects objects from a webcam in real time, shows their names and says them aloud.

## Features
- Detects thousands of object categories using YOLOE (prompt-free)
- Desktop interface built with PySide6
- Voice output with an on/off option

## Installation
```bash
pip install -r requirements.txt
```

## Usage
```bash
python gui.pyw
```
Click **Start Camera** to begin and **Stop** to end.

To run without the GUI (no voice):
```bash
python main.py
```
The model is downloaded automatically on the first run.
