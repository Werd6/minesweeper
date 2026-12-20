# minesweeper

A Tkinter minesweeper played across a grid of pop-up windows. The board is 10 rows by 17 columns; each cell is its own 80x80 always-on-top window. The first click is always safe, revealed empty cells disappear, numbered cells turn green, and hitting a mine shows GAME OVER.

## Running from source

Requires Python 3.11+ with Tkinter (bundled with python.org installers).

```bash
python main.py
```

## Building a standalone Windows executable

A GitHub Actions workflow builds a single-file `main.exe` that needs no Python on the target machine.

- Automatic: push a tag like `v1.0.0` to build and attach `main.exe` to a GitHub Release.
- Manual: run the "Build Windows" workflow from the Actions tab (`workflow_dispatch`); the exe is uploaded as a build artifact.

To build locally on Windows:

```bash
pip install -r requirements.txt
pyinstaller --onefile --windowed --name main main.py
```

The result is `dist/main.exe`.

## Note

`main.exe` is unsigned, so Windows SmartScreen may warn on first run. Choose "More info" then "Run anyway" to launch it.
