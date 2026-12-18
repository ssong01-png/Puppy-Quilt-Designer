import matplotlib.pyplot as plt
import csv
from pathlib import Path
from image_process import load_image
from quadtree import Node
from uniform import uniform_grid
from palette import FABRIC_PALETTE, select_palette, closest_color
from visualization import draw_quilt
from evaluation import evaluate
from validation import validate


if __name__ == "__main__":
    image_path = input("Enter your path: ")
    pixels = load_image(image_path)
    height, width= pixels.shape[:2]
    max_pieces= int(input("Enter maximum number of pieces: "))
    max_colors= int(input("Enter maximum number of colors: "))
    
    tree = Node(0,0,width,height,pixels)
    tree.constraint(max_pieces=max_pieces, min_size=8)
    
    quad_pieces= tree.pieces()
    uniform_pieces = uniform_grid(pixels, max_pieces, min_size=8)
    reference_pieces= uniform_grid(pixels, 1024, min_size=8)
    
    select_palette=select_palette(reference_pieces,FABRIC_PALETTE, max_colors)
    
    for i in quad_pieces:
        i.color = closest_color(i.color, select_palette)
    for i in uniform_pieces:
        i.color = closest_color(i.color, select_palette)
        
    print("\n--- Uniform Grid ---")
    validate(pixels, uniform_pieces, max_pieces, max_colors)
    
    uniform_mse= evaluate(pixels, uniform_pieces)
    
    print("\n--- Adaptive Quadtree ---")
    validate(pixels, quad_pieces, max_pieces, max_colors)
    
    quad_mse= evaluate(pixels, quad_pieces)
    
    if uniform_mse > 0:
        improvement=((uniform_mse-quad_mse)/uniform_mse)*100
        print("\nMSE reduction:", round(improvement, 2), "%")
        
    fig, axes = plt.subplots(1,2,figsize=(18,6))
    
    '''
    axes[0].imshow(pixels)
    axes[0].set_title("Original Image")
    axes[0].axis("off")   
    '''
    draw_quilt(uniform_pieces, width, height, axes[0])

    axes[0].set_title(
        f"Uniform Grid\n"
        f"{len(uniform_pieces)} pieces\n"
        f"MSE: {uniform_mse:.2f}"
    )
    
    draw_quilt(quad_pieces, width, height, axes[1])

    axes[1].set_title(
        f"Adaptive Quadtree\n"
        f"{len(quad_pieces)} pieces\n"
        f"MSE: {quad_mse:.2f}"
    )

    plt.tight_layout()
    plt.savefig(f"{Path(image_path).stem}_{max_pieces}_{max_colors}.png", dpi=300)
    plt.show()