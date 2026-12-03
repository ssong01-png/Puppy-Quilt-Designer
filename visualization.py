import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from image_process import load_image
from quadtree import Node
from svg import export_svg
from palette import closest_color, extract_palette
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
    image_path = input("Enter your image path: ")
    pixels = load_image(image_path)

    height, width = pixels.shape[:2]

    root = Node(0, 0, width, height, pixels)
    
    max_pieces=int(input("Enter maximum number of pieces:"))
    max_colors= int(input("Enter maximum number of colors:"))
    root.constraint(max_pieces=max_pieces, min_size=8)
    
    leaves = root.pieces()
    print("Maximum allowed pieces:", max_pieces)
    print("Actual pieces:", len(leaves))
    assert len(leaves) <= max_pieces
    
    selected_palette = extract_palette(leaves, max_colors, alpha=6)
    
    for i in leaves:
        i.color = closest_color(i.color, selected_palette)
        
    export_svg(leaves, width, height, "quilt.svg")
    fig, axes = plt.subplots(1, 2, figsize=(12, 6))

    # Original image
    axes[0].imshow(pixels)
    axes[0].set_title("Original Image")
    axes[0].axis("off")

    # Quilt pattern
    draw_quilt(leaves, width, height, axes[1])
    axes[1].set_title(f"Quilt Pattern ({len(leaves)} pieces)")

    plt.tight_layout()
    plt.show()