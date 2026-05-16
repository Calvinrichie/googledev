python -m pip install Pillow; python image_sorter.py

from PIL import Image
import colorsys

def get_average_color(image_path):
    """Calculates the average color by resizing the image to a 1x1 pixel."""
    with Image.open(image_path) as img:
        img = img.convert('RGB')
        # Resizing to 1x1 is a quick way to get the average color
        avg_color_img = img.resize((1, 1), resample=Image.Resampling.BILINEAR)
        return avg_color_img.getpixel((0, 0))

def sort_images_by_color(image_paths):
    """Sorts a list of image paths by converting RGB to HSV."""
    image_color_data = []
    
    for path in image_paths:
        avg_color = get_average_color(path)
        if avg_color is not None:
            # Convert RGB (0-255) to HSV (0.0-1.0)
            r, g, b = [x / 255.0 for x in avg_color]
            h, s, v = colorsys.rgb_to_hsv(r, g, b)
            
            # Sort Key: Primary=Hue, Secondary=Value, Tertiary=Saturation
            sort_key = (h, v, s)
            image_color_data.append((sort_key, path))
            
    # Sort the list based on the sort_key
    image_color_data.sort(key=lambda item: item[0])
    
    # Return just the sorted paths
    return [item[1] for item in image_color_data]
