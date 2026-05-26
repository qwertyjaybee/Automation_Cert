# Certificate Generation Automation (Quattrocento-Bold)

This script automates the process of extracting full names and email addresses from a survey/evaluation CSV file and generating custom certificates by writing names onto a template image.

## Setup & Prerequisites
The script uses **Python 3** and the **Pillow** library for image manipulation.

To install dependencies:
```bash
pip install Pillow
```

## How to Run
Execute the following command in your terminal:
```bash
python generate_certificates.py
```

## Configuration
You can customize settings directly in `generate_certificates.py` under the `# --- CONFIGURATION ---` block:
- **`CSV_PATH`**: Path to the source CSV file.
- **`TEMPLATE_PATH`**: Path to the certificate template image.
- **`OUTPUT_DIR`**: Directory where generated certificates are saved.
- **`X`, `Y`, `W`, `H`**: Bounding box coordinates for name placement centering (currently set to `X: 825, Y: 2321, W: 4775, H: 300`).
- **`FONT_NAME`**: TrueType font to use. Defaults to `"Quattrocento-Bold.ttf"`.
- **`FONT_COLOR`**: RGB tuple for the text (set to `(255, 255, 255)` for white).
- **`MAX_FONT_SIZE`**: The regular starting font size (set to `300`).
- **`MAX_RENDER_WIDTH`**: The safe horizontal limit for the certificate page (defaults to `W`). If a name exceeds this width, it will automatically scale down.

## Sizing & Scaling Behavior
- Standard names will render at the full **300 px** size.
- Long names will automatically shrink to fit within the `MAX_RENDER_WIDTH` limit (e.g., `"Treksi Joy Mahabang Pangalan Test"` automatically scales down to `294px`).
- Text is perfectly centered horizontally and vertically using the specified bounding box coordinates.
