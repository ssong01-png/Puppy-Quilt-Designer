import numpy as np
from quadtree import Node

def uniform_grid(pixels, max_pieces, min_size):
    height, width=pixels.shape[:2]
    if max_pieces < 1:
        raise ValueError("Maximum pieces must be at least 1")
    
    grid_size = int(np.sqrt(max_pieces))
    rows = min(grid_size, max(1,height//min_size))
    cols = min(grid_size, max(1,width//min_size))
    
    x_edges= np.linspace(0,width,cols+1,dtype=int)
    y_edges= np.linspace(0,height, rows+1, dtype=int)
    
    pieces=[]
    
    for row in range (rows):
        for col in range(cols):
            x=x_edges[col]
            y=y_edges[row]
            
            piece_w = x_edges[col+1]-x
            piece_h = y_edges[row+1]-y
            
            region = pixels[
                y:y+piece_h,
                x:x+piece_w
            ]
            node=Node(
                x,
                y,
                piece_w,
                piece_h,
                region
            )
            pieces.append(node)
    return pieces
            
            