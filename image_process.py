from PIL import Image
import numpy as np

def load_image(image_path):
    image = Image.open(image_path)
    image = image.convert("RGB")
    pixels = np.array(image)

    return pixels

def color_average(region):
    return np.mean(region, axis=(0,1))

def color_error(region):
    mean= color_average(region)
    error=np.mean((region-mean)**2)
    return error

if __name__ == "__main__":
    image_path = input("Enter your image path: ")
    pixels = load_image(image_path)

    print("Array shape:", pixels.shape)
    print("Average color:", color_average(pixels))
    print("Color error:", color_error(pixels))
