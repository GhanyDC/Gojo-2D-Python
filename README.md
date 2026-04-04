# Gojo 2D Python

Small Python/OpenGL project that renders pixel art from a text file using `pygame`, `PyOpenGL`, and instanced drawing.

The current setup loads `pixel_map.txt`, maps each symbol to an RGB color, and draws the full image on a square OpenGL canvas.

## Features

- Renders pixel art from a plain-text grid file
- Uses OpenGL shaders for drawing
- Uses instanced rendering to draw one square per pixel efficiently
- Keeps project settings centralized in `config.py`

## Requirements

- Python 3
- A machine with OpenGL 3.3 support

Python packages:

- `pygame`
- `PyOpenGL`
- `numpy`

## Installation

Create and activate a virtual environment if you want an isolated setup, then install dependencies:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install pygame PyOpenGL numpy
```

## Run

From the project root:

```powershell
python main.py
```

This opens a `700 x 700` OpenGL window and draws the pixel-art scene defined in `pixel_map.txt`.

## Project Structure

- `main.py`: application entry point, OpenGL setup, render loop, and instanced draw call
- `config.py`: display size, background color, and grid size
- `shader.py`: vertex and fragment shader source plus shader compilation/linking
- `square.py`: unit-square geometry and VAO/VBO/EBO setup
- `texture_loader.py`: converts symbol-based pixel art into RGB arrays
- `pixel_map.txt`: pixel-art source data

## How The Pixel Map Works

`pixel_map.txt` is a grid of space-separated symbols such as `A`, `B`, `C`, and so on.

Each symbol is translated into an RGB color in `texture_loader.py`. Comment lines starting with `#` and blank lines are ignored.

Example row format:

```text
A A A B B C C
```

To change the artwork:

1. Edit `pixel_map.txt`
2. Keep the data aligned with `GRID_SIZE` in `config.py`
3. Update the `color_map` in `texture_loader.py` if you introduce new symbols

## Configuration

Key settings in `config.py`:

- `DISPLAY_WIDTH` and `DISPLAY_HEIGHT`: window size
- `BACKGROUND_COLOR`: OpenGL clear color
- `GRID_SIZE`: number of pixels per side in the rendered grid

The current project is configured for a `142 x 142` pixel grid.

## Notes

- The render loop exits when the window is closed.
- The project currently renders a static image rather than an interactive scene.
- If the app fails to start, verify your graphics drivers and OpenGL support first.
