import numpy as np

def reconstruct_image(pieces, width, height):
    reconstructed=np.zeros(
        (height, width,3),
        dtype=np.uint8
    )
    for i in pieces:
        reconstructed[i.y: i.y + i.height,i.x:i.x +i.width]=i.color
        
    return reconstructed

def calculate_mse(original, reconstructed):
    orignal=original.astype(float)
    reconstructed=reconstructed.astype(float)
    
    return np.mean((original-reconstructed)**2)

def evaluate(pixels,pieces):
    height, width= pixels.shape[:2]
    reconstructed= reconstruct_image(pieces, width, height)
    mse=calculate_mse(pixels, reconstructed)
    
    areas=[i.width * i.height for i in pieces]
    
    unique_colors=set(tuple(map(int, i.color))for i in pieces)
    
    print("\n---Design Evalueation---")
    print("MSE:", round(mse,2))
    return mse