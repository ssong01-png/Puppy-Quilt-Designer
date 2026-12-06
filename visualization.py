import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from image_process import load_image
from quadtree import Node
from svg import export_svg
from palette import closest_color, FABRIC_PALETTE, select_palette
from evaluation import evaluate

def draw_quilt(pieces, width, height,region):
    for i in pieces:
        rect= Rectangle(
            (i.x, i.y),
            i.width,
            i.height,
            facecolor=i.color/255,
            edgecolor="black",
            linewidth=0.3
        )
        region.add_patch(rect)

    region.set_xlim(0, width)
    region.set_ylim(height, 0)
    region.set_aspect("equal")
    region.axis("off")
    
if __name__ == "__main__":

    # Load image
    #image_path = input("Enter your image path: ")
    pixels = load_image("puppy.png")

    height, width = pixels.shape[:2]

    # User-defined constraints
    max_pieces = int(input("Enter maximum number of pieces: "))
    max_colors = int(input("Enter maximum number of colors: "))

    if max_pieces < 1:
        raise ValueError("Maximum pieces must be at least 1")

    if not 1 <= max_colors <= len(FABRIC_PALETTE):
        raise ValueError("Maximum colors must be between 1 and 64")

    # Adaptive quadtree subdivision
    root = Node(0, 0, width, height, pixels)

    root.constraint(max_pieces=max_pieces, min_size=8)

    leaves = root.pieces()

    # Select fabric colors
    selected_palette = select_palette(
        leaves, FABRIC_PALETTE, max_colors
    )

    # Color matching
    for i in leaves:
        i.color = closest_color(i.color, selected_palette)
        
    # Design evaluation
    mse=evaluate(pixels, leaves)

    # Count actual colors
    unique_colors = set(tuple(map(int, i.color)) for i in leaves)

    # Validation
    print("\n--- Design Results ---")
    print("Maximum allowed pieces:", max_pieces)
    print("Actual pieces:", len(leaves))

    print("Maximum allowed colors:", max_colors)
    print("Selected colors:", len(selected_palette))
    print("Actual colors:", len(unique_colors))

    print("\nSelected palette:")
    print(selected_palette)

    print("\nActual RGB values:")
    print(unique_colors)

    assert len(leaves) <= max_pieces
    assert len(unique_colors) <= max_colors

    # Export SVG
    export_svg(leaves, width, height, "quilt.svg")

    # Visualization
    fig, axis = plt.subplots( figsize=(6, 6))

    # Quilt pattern
    draw_quilt(leaves, width, height, axis)

    axis.set_title(
        f"Quilt Pattern ({len(leaves)} pieces, "
        f"{len(unique_colors)} colors)\n"
        f"MSE: {mse:.2f}"
    )

    plt.tight_layout()
    plt.show()
