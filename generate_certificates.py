import os
import csv
import re
from PIL import Image, ImageDraw, ImageFont

# --- CONFIGURATION ---
CSV_PATH = "pre-req/Evaluation_Form2026-05-25_20_27_44.csv"
TEMPLATE_PATH = "pre-req/cert-template.png"
OUTPUT_DIR = "output_certificates"

# Bounding box for the name placement
X = 825
Y = 2321
W = 4775
H = 300

# Text rendering options
FONT_NAME = "Quattrocento-Bold.ttf"
FONT_COLOR = (255, 255, 255)  # White text
MAX_FONT_SIZE = 300           # Starting font size (regular size) for calculation
MIN_FONT_SIZE = 24            # Minimum size if name is extremely long
MAX_RENDER_WIDTH = 3000       # Use 3000px for scaling limit to fit underline

def find_quattrocento_font():
    """
    Search for Quattrocento-Bold.ttf in common Windows locations.
    """
    candidates = [
        # Check local folder
        "Quattrocento-Bold.ttf",
        # Check Windows User AppData Fonts folder (where user-installed fonts go)
        os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts\Quattrocento-Bold.ttf"),
        # Check System Fonts folder
        r"C:\Windows\Fonts\Quattrocento-Bold.ttf"
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    # If not found, return the font name itself and let PIL try to find it
    return FONT_NAME

def sanitize_filename(name):
    """
    Remove invalid characters from the name to make it safe for file saving.
    """
    return re.sub(r'[\\/*?:"<>|]', "", name).strip()

def get_optimal_font(draw, text, font_path, max_width, start_size, min_size):
    """
    Dynamically scale down the font size until the text fits within max_width.
    """
    current_size = start_size
    while current_size >= min_size:
        try:
            font = ImageFont.truetype(font_path, current_size)
        except IOError:
            print(f"Warning: Could not load font at '{font_path}'. Falling back to default.")
            return ImageFont.load_default(), current_size

        # Measure text boundaries
        bbox = draw.textbbox((0, 0), text, font=font)
        text_w = bbox[2] - bbox[0]

        # Only scale down if width exceeds the maximum allowed width
        if text_w <= max_width:
            return font, current_size
        
        current_size -= 2  # Decrease font size and try again
        
    return ImageFont.truetype(font_path, min_size), min_size

def main():
    # Ensure output directory exists
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        print(f"Created output directory: {OUTPUT_DIR}")

    # Check if template image exists
    if not os.path.exists(TEMPLATE_PATH):
        print(f"Error: Template image not found at '{TEMPLATE_PATH}'")
        return

    # Check if CSV exists
    if not os.path.exists(CSV_PATH):
        print(f"Error: CSV file not found at '{CSV_PATH}'")
        return

    # Find the font path
    font_path = find_quattrocento_font()
    print(f"Using font: {font_path}")

    print("Starting certificate generation...")
    print(f"Template size verification in progress...")

    # Calculate center of the bounding box
    center_x = X + (W / 2)
    center_y = Y + (H / 2)

    generated_count = 0

    with open(CSV_PATH, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        # Strip whitespace from headers
        reader.fieldnames = [name.strip() for name in reader.fieldnames]
        
        for row_num, row in enumerate(reader, start=2):
            email = row.get("Email", "").strip()
            full_name = row.get("Full Name", "").strip()

            if not full_name:
                print(f"Skipping row {row_num}: Full Name is empty.")
                continue

            print(f"\nProcessing: {full_name} ({email})")

            # Open image template
            try:
                with Image.open(TEMPLATE_PATH) as img:
                    # Make a mutable copy of the image to draw on
                    cert_img = img.copy()
                    draw = ImageDraw.Draw(cert_img)

                    # Get the optimal font size to fit the name
                    font, selected_size = get_optimal_font(
                        draw=draw,
                        text=full_name,
                        font_path=font_path,
                        max_width=MAX_RENDER_WIDTH,
                        start_size=MAX_FONT_SIZE,
                        min_size=MIN_FONT_SIZE
                    )
                    
                    print(f"-> Selected font size: {selected_size}pt")

                    # Draw the text centered at (center_x, center_y)
                    # "mm" means Middle Horizontal, Middle Vertical alignment
                    draw.text(
                        (center_x, center_y),
                        full_name,
                        font=font,
                        fill=FONT_COLOR,
                        anchor="mm"
                    )

                    # Save the certificate
                    safe_name = sanitize_filename(full_name)
                    output_filename = f"{safe_name}.png"
                    output_path = os.path.join(OUTPUT_DIR, output_filename)
                    
                    cert_img.save(output_path, "PNG")
                    print(f"-> Saved: {output_path}")
                    generated_count += 1

            except Exception as e:
                print(f"Error generating certificate for {full_name}: {e}")

    print(f"\nFinished! Successfully generated {generated_count} certificate(s) in '{OUTPUT_DIR}/'.")

if __name__ == "__main__":
    main()
