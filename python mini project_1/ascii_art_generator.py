from PIL import Image

# ------------------------------
# ASCII Art Generator
# ------------------------------

# ASCII characters used to represent pixels (from dark to light)
ASCII_CHARS = ["@", "#", "S", "%", "?", "*", "+", ";", ":", ",", "."]

def resize_image(image, new_width=100):
    """Resize image maintaining aspect ratio"""
    width, height = image.size
    ratio = height / width / 1.65  # Adjust for font aspect ratio
    new_height = int(new_width * ratio)
    resized_image = image.resize((new_width, new_height))
    return resized_image

def grayify(image):
    """Convert image to grayscale"""
    return image.convert("L")

def pixels_to_ascii(image):
    """Map each pixel to an ASCII char"""
    pixels = image.getdata()
    ascii_str = ""
    for pixel in pixels:
        ascii_str += ASCII_CHARS[pixel // 25]  # 0–255 → 0–10
    return ascii_str

def image_to_ascii(image_path, new_width=100):
    """Main function to convert image to ASCII"""
    try:
        image = Image.open(image_path)
    except:
        print("❌ Unable to open image file!")
        return

    # Convert steps
    image = resize_image(image, new_width)
    image = grayify(image)
    ascii_str = pixels_to_ascii(image)

    # Format string into lines
    pixel_count = len(ascii_str)
    ascii_image = "\n".join(
        [ascii_str[i:(i + new_width)] for i in range(0, pixel_count, new_width)]
    )

    # Output
    print(ascii_image)

    # Save to file
    with open("ascii_art.txt", "w") as f:
        f.write(ascii_image)
    print("\n✅ ASCII art saved to 'ascii_art.txt'!")

# ------------------------------
# Run Program
# ------------------------------

path = input("Enter image path (example: sample.jpg): ")
width = input("Enter output width (default 100): ")

if width.strip() == "":
    width = 100
else:
    width = int(width)

image_to_ascii(path, width)
