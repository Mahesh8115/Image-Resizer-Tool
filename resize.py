import os
import argparse
from PIL import Image


def resize_and_convert(input_folder, output_folder, width, height, output_format=None):
    print("Current directory:", os.getcwd())

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for filename in os.listdir(input_folder):
        filepath = os.path.join(input_folder, filename)

        if not filename.lower().endswith(('.png', '.jpg', '.jpeg', '.webp', '.bmp')):
            print(f"Skipping non-image file: {filename}")
            continue

        try:
            img = Image.open(filepath)
            resized_img = img.resize((width, height))

            name, ext = os.path.splitext(filename)
            new_ext = f".{output_format.lower()}" if output_format else ext
            output_path = os.path.join(output_folder, name + new_ext)

            resized_img.save(output_path)
            print(f"Processed: {filename} → {output_path}")
        except Exception as e:
            print(f"Error processing {filename}: {e}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Batch Image Resizer & Converter")
    parser.add_argument("--input", default="input_images",
                        help="Input folder path")
    parser.add_argument("--output", default="output_images",
                        help="Output folder path")
    parser.add_argument("--width", type=int, default=800, help="Resize width")
    parser.add_argument("--height", type=int,
                        default=800, help="Resize height")
    parser.add_argument("--format", default=None,
                        help="Output format (e.g. png, jpg)")

    args = parser.parse_args()
    resize_and_convert(args.input, args.output, args.width,
                       args.height, args.format)
