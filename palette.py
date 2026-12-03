import numpy as np
from sklearn.cluster import KMeans

FABRIC_PALETTE = np.array([
    # Neutral colors
    [255, 255, 255],  # White
    [245, 245, 245],  # Off White
    [210, 208, 206],  # Light Gray
    [150, 150, 150],  # Gray
    [80, 80, 80],     # Dark Gray
    [25, 25, 25],     # Black

    # Brown and Beige
    [255, 240, 210],  # Cream
    [198, 161, 126],  # Beige
    [210, 180, 140],  # Tan
    [193, 143, 89],   # Camel
    [150, 105, 75],   # Brown
    [101, 67, 33],    # Chocolate
    [48, 37, 34],     # Dark Brown

    # Red and Pink
    [255, 192, 203],  # Light Pink
    [191, 56, 117],   # Pink
    [229, 115, 139],  # Rose
    [220, 50, 50],    # Red
    [128, 30, 40],    # Dark Red

    # Yellow and Orange
    [255, 244, 163],  # Light Yellow
    [245, 212, 66],   # Yellow
    [197, 160, 40],   # Mustard
    [239, 140, 50],   # Orange
    [188, 86, 36],    # Burnt Orange

    # Green
    [181, 226, 202],  # Mint
    [165, 201, 108],  # Light Green
    [67, 135, 71],    # Green
    [128, 128, 64],   # Olive
    [34, 84, 61],     # Forest Green
    [25, 60, 43],     # Dark Green

    # Blue
    [180, 216, 238],  # Light Blue
    [114, 184, 229],  # Sky Blue
    [50, 100, 180],   # Blue
    [35, 54, 94],     # Navy
    [64, 181, 173],   # Turquoise
    [40, 109, 115],   # Teal

    # Purple
    [212, 194, 232],  # Lavender
    [178, 148, 199],  # Lilac
    [128, 84, 163],   # Purple
    [75, 48, 94],     # Dark Purple
    [113, 59, 98],     # Plum
    
    # Muted greens
    [156, 175, 136],
    [128, 157, 123],
    [117, 139, 105],
    [104, 140, 120],
    [188, 203, 180],

    # Warm neutrals
    [238, 234, 229],
    [185, 178, 170],
    [163, 151, 137],
    [227, 220, 208],
    [205, 197, 186],

    # Natural browns
    [207, 182, 152],
    [185, 154, 124],
    [171, 128, 94],
    [136, 95, 71],
    [110, 81, 65],
])


def closest_color(color, palette):
    color = np.asarray(color, dtype=float)
    palette = np.asarray(palette, dtype=float)
    
    distances= np.sum((palette-color)**2, axis=1)
    index=np.argmin(distances)
    return palette[index]

def extract_palette(pieces, max_colors, alpha=6):
    if not pieces:
        raise ValueError("No quilt pieces found")
    if max_colors < 1 or alpha < 0:
        raise ValueError("Invalid color parameters")
    
    colors = np.array(
        [i.color for i in pieces],
        dtype = float
    )
    areas = np.array(
        [i.width * i.height for i in pieces],
        dtype = float
    )
    errors = np.array(
        [i.error for i in pieces],
        dtype = float
    )
    if errors.max()>0:
        errors = errors /errors.max()
        
    weights = areas * (1+ alpha*errors)
    n_clusters=min(
        max_colors, len(np.unique(colors, axis=0))
    )
    kmeans= KMeans(
        n_clusters=n_clusters,
        random_state=42,
        n_init=10
    )
    kmeans.fit(colors, sample_weight=weights)
    return np.clip(
        np.round(kmeans.cluster_centers_),
        0,255
    ).astype(int)