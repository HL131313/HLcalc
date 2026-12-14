# HL Calc

Lightweight calculator built with Python + Pygame for **640x480** displays at **15 FPS**, designed for **Mini Plus** and **Mini** running **Onion OS**.

## Installation (No Releases)
This project **does not provide GitHub Releases**. To install:
1. Download the source code directly from the repository (**Code -> Download ZIP** or `git clone`).
2. Copy the app folder into the **`apps`** directory on the SD card of your handheld running **Onion OS**.

## Audio (No Music by Default)
No music files are included in the repository by default. If you want background audio, place your own audio file (`music.ogg`, `music.wav`, or `music.mp3`) inside the app folder and toggle mute/unmute with **Y**.

## Features
* Grid navigation using the handheld controls.
* 12 color palettes automatically saved in JSON (**L2** or **Tab**).
* Optional custom audio support without bundling copyrighted music.
* Division and subtraction symbols drawn via geometry so they render cleanly regardless of font glyphs.
* Custom font support (`fonte.ttf`, `HackNerdFontMono-Regular.ttf`, `HackNerdFont-Regular.ttf`, or `font.ttf`) inside the app folder, with automatic fallback.

## Controls
* **D-Pad / Arrow keys:** navigate the keypad grid
* **A / Enter:** press button / calculate
* **X:** backspace (delete last character)
* **Y:** mute/unmute audio (when an audio file is placed in the app folder)
* **L2 / Tab:** cycle and save color theme
* **B:** quit and save settings
