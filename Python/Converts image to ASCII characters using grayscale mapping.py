from PIL import Image

def image_to_ascii(image_path, width=100):
    chars = "@%#*+=-:. "
    img = Image.open(image_path)
    wpercent = (width / float(img.size[0]))
    height = int((float(img.size[1]) * float(wpercent)))
    img = img.resize((width, height)).convert("L")

    ascii_art = ""
    for y in range(img.height):
        for x in range(img.width):
            pixel = img.getpixel((x, y))
            ascii_art += chars[pixel * len(chars) // 256]
        ascii_art += "\n"

    return ascii_art

# Example usage
print(image_to_ascii("sample.jpg"))
