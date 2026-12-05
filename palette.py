import numpy as np

FABRIC_PALETTE = np.array([
    # Neutral colors
    [255, 255, 255],  # White
    [250, 249, 246],  # Off white
    [224, 224, 224],  # Light gray
    [192, 192, 192],  # Silver
    [150, 150, 150],  # Medium gray
    [100, 100, 100],  # Dark gray
    [50, 50, 50],     # Charcoal
    [0, 0, 0],        # Black

    # Cream and beige
    [255, 248, 220],  # Cornsilk
    [245, 245, 220],  # Beige
    [250, 235, 215],  # Antique white
    [245, 222, 179],  # Wheat
    [232, 213, 183],  # Cream beige
    [210, 180, 140],  # Tan
    [195, 176, 145],  # Khaki
    [184, 169, 154],  # Taupe

    # Brown
    [222, 184, 135],  # Burlywood
    [193, 154, 107],  # Camel
    [205, 133, 63],   # Peru
    [184, 115, 51],   # Copper
    [160, 82, 45],    # Sienna
    [139, 90, 43],    # Medium brown
    [101, 67, 33],    # Dark brown
    [62, 39, 35],     # Espresso

    # Red and pink
    [255, 192, 203],  # Light pink
    [244, 160, 181],  # Dusty pink
    [255, 105, 180],  # Hot pink
    [219, 112, 147],  # Rose
    [250, 128, 114],  # Salmon
    [255, 0, 0],      # Red
    [178, 34, 34],    # Brick red
    [128, 0, 0],      # Maroon

    # Yellow and orange
    [255, 250, 205],  # Light yellow
    [255, 255, 0],    # Yellow
    [255, 215, 0],    # Gold
    [225, 173, 1],    # Mustard
    [255, 218, 185],  # Peach
    [255, 179, 71],   # Light orange
    [255, 140, 0],    # Orange
    [210, 105, 30],   # Burnt orange

    # Green
    [208, 240, 192],  # Pale green
    [144, 238, 144],  # Light green
    [135, 169, 107],  # Sage green
    [128, 128, 0],    # Olive
    [107, 142, 35],   # Olive green
    [34, 139, 34],    # Forest green
    [0, 128, 0],      # Green
    [0, 66, 37],      # Dark green

    # Blue and cyan
    [176, 224, 230],  # Powder blue
    [135, 206, 235],  # Sky blue
    [100, 149, 237],  # Cornflower blue
    [64, 224, 208],   # Turquoise
    [0, 128, 128],    # Teal
    [70, 130, 180],   # Steel blue
    [0, 0, 255],      # Blue
    [0, 0, 128],      # Navy

    # Purple
    [230, 230, 250],  # Lavender
    [216, 191, 216],  # Thistle
    [200, 162, 200],  # Lilac
    [186, 85, 211],   # Orchid
    [147, 112, 219],  # Medium purple
    [138, 43, 226],   # Blue violet
    [128, 0, 128],    # Purple
    [75, 0, 130]      # Indigo
], dtype=np.uint8)


def closest_color(color, palette):
    color = np.asarray(color, dtype=float)
    palette = np.asarray(palette, dtype=float)
    
    distances= np.sum((palette-color)**2, axis=1)
    index=np.argmin(distances)
    return palette[index].astype(np.uint8)


def select_palette(pieces, palette, max_colors):
    if not 1 <= max_colors <= len(palette):
        raise ValueError("Invalid maximum number of colors")

    palette = np.asarray(palette, dtype=float)

    colors = np.array(
        [i.color for i in pieces], dtype=float
    )

    areas = np.array(
        [i.width * i.height for i in pieces],
        dtype=float
    )

    distances = np.sum(
        (colors[:, None, :] - palette[None, :, :]) ** 2,
        axis=2
    )

    selected_indices = []

    current_errors = np.full(len(pieces), np.inf)

    for _ in range(max_colors):

        best_index = None
        best_error = np.inf

        for j in range(len(palette)):

            if j in selected_indices:
                continue
            
            new_errors = np.minimum(
                current_errors, distances[:, j]
            )

            total_error = np.sum(new_errors * areas)

            if total_error < best_error:
                best_error = total_error
                best_index = j

        selected_indices.append(best_index)

        current_errors = np.minimum(
            current_errors, distances[:, best_index]
        )

    return palette[selected_indices].astype(np.uint8)
