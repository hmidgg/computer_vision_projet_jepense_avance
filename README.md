# Kese7 Controller

A computer vision-based system designed for hands-free computer control, allowing users to manipulate the mouse cursor and trigger the system's on-screen keyboard using specific hand gestures.

## ⚠️ System Requirements & Compatibility
This project is **exclusively developed for Linux environments** (tested on Ubuntu 24.04). 
- **Operating System:** It does not support Windows as it relies on native Linux OS interfaces, including `gsettings` for keyboard management and `V4L2` (Video4Linux2) for direct camera hardware interaction.
- **Environment:** Requires a Linux distribution with X11/Wayland support to handle graphics and input simulation correctly.

## 🛠 Technical Insights & Learning Outcomes
Building this project involved overcoming several complex engineering challenges:
- **OS Internals:** Gained a deep understanding of interacting with native OS input methods rather than relying on external software overlays.
- **Resource Management:** Resolved issues regarding hardware access permissions and library dependency conflicts (e.g., Qt font configuration).
- **Control Theory:** Implemented a "Deadzone" algorithm to filter out natural hand tremors, ensuring cursor stability.
- **Systems Integration:** Seamlessly integrated computer vision pipelines (OpenCV, MediaPipe) with low-level OS input simulation (PyAutoGUI).

## 🚀 Getting Started
1. **Activate your environment:** 
```bash
   conda activate vision_env
   Launch the application:

Bash

   python3 tuf_shell.py

    Usage:

        The system tracks your index finger for cursor movement.

        Hold your hand steady to trigger a "Dwell Click" (indicated by the visual timer).

        Perform a "Pinch" gesture (bringing your thumb and pinky tips together) to toggle the system's on-screen keyboard.