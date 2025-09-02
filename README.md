# beets-tui

Terminal ncurses interface for managing your beets music library.

## Requirements
- Python 3
- beets
- python-curses

## Installation
1. Install beets:
   - Arch Linux: `yay -S beets`
   - Other systems: `pip install beets` or `apt install beets`
2. Install python-curses (if not available):
   - Arch Linux: `sudo pacman -S python-curses`
   - Ubuntu: `sudo apt install python3-curses`

## Usage
```sh
python tui.py
```

## Features
- Browse, search, edit, delete, play tracks
- Bulk edit artists
- Import files
- Library statistics
- Error handling
- Path configuration in `config.py`

## Keyboard Shortcuts
- Arrows / j k: navigation
- Space: select track
- a: bulk edit artists
- e: edit metadata
- d: delete
- p: play
- i: import file
- s: statistics
- /: search
- q: quit

## Configuration
Edit the `config.py` file to set music, import, and beets paths.

## License
MIT
