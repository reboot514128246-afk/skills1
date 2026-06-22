import os
import sys

from pdf2image import convert_from_path




def convert(pdf_path, output_dir, max_dim=1000):
    # Hard limits to prevent resource exhaustion
    MAX_PAGES = 100
    MAX_ALLOWED_DIM = 5000

    if max_dim > MAX_ALLOWED_DIM:
        print(f"ERROR: max_dim {max_dim} exceeds maximum allowed {MAX_ALLOWED_DIM}")
        sys.exit(1)

    try:
        images = convert_from_path(pdf_path, dpi=200)
    except Exception as e:
        print(f"ERROR: Failed to convert PDF: {e}")
        sys.exit(1)

    if len(images) > MAX_PAGES:
        print(f"ERROR: PDF has too many pages ({len(images)}). Maximum allowed is {MAX_PAGES}.")
        sys.exit(1)

    for i, image in enumerate(images):
        width, height = image.size
        if width > max_dim or height > max_dim:
            scale_factor = min(max_dim / width, max_dim / height)
            new_width = int(width * scale_factor)
            new_height = int(height * scale_factor)
            image = image.resize((new_width, new_height))
        
        image_path = os.path.join(output_dir, f"page_{i+1}.png")
        image.save(image_path)
        print(f"Saved page {i+1} as {image_path} (size: {image.size})")

    print(f"Converted {len(images)} pages to PNG images")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: convert_pdf_to_images.py [input pdf] [output directory]")
        sys.exit(1)
    pdf_path = sys.argv[1]
    output_directory = sys.argv[2]
    convert(pdf_path, output_directory)
