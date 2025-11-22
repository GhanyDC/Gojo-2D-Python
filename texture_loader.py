import numpy as np


def load_pixel_art(filename, grid_size):
    color_map = {
        "A": (84.0/255.0, 43.0/255.0, 135.0/255.0),  # DARK PURPLE
        "B": (119.0/255.0, 106.0/255.0, 134.0/255.0),  # LIGHT PURPLE
        "C": (140.0/255.0, 139.0/255.0, 173.0/255.0),
        "D": (2.0/255.0, 254.0/255.0, 255.0/255.0),
        "E": (104.0/255.0, 177.0/255.0, 246.0/255.0),
        "F": (0.0/255.0, 0.0/255.0, 0.0/255.0),
        "G": (151.0/255.0, 67.0/255.0, 227.0/255.0),
        "H": (32.0/255.0, 28.0/255.0, 65.0/255.0),
        "I": (150.0/255.0, 102.0/255.0, 128.0/255.0),
        "J": (42.0/255.0, 24.0/255.0, 86.0/255.0),
        "K": (165.0/255.0, 170.0/255.0, 202.0/255.0),
        "L": (177.0/255.0, 143.0/255.0, 159.0/255.0),
        "M": (122.0/255.0, 81.0/255.0, 115.0/255.0),
        "N": (100.0/255.0, 85.0/255.0, 140.0/255.0),
        "O": (134.0/255.0, 107.0/255.0, 142.0/255.0),
        "P": (150.0/255.0, 29.0/255.0, 36.0/255.0),
        "Q": (89.0/255.0, 223.0/255.0, 248.0/255.0),
        "R": (41.0/255.0, 95.0/255.0, 247.0/255.0),
    }

    with open(filename, "r") as file:
        lines = file.readlines()

    pixel_colors = np.zeros((grid_size, grid_size, 3), dtype=np.float32)

    row = 0  # Track valid pixel rows
    for line in lines:
        line = line.strip()
        if line.startswith("#") or not line:  # Ignore comments and empty lines
            continue

        pixels = line.split(" ")
        for col, pixel in enumerate(pixels):
            if col < grid_size and row < grid_size:
                pixel_colors[row, col] = color_map.get(pixel, (0.0, 0.0, 0.0))  # Default to black
        row += 1  # Increment row only for valid lines

    return pixel_colors

