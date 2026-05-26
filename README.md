# Certificate Generation Automation (Quattrocento-Bold)

This script automates the process of extracting full names and email addresses from a survey/evaluation CSV file and generating custom certificates by writing names onto a template image.

## Setup & Prerequisites
To run this script, you will need **Python** installed on your system.

1. **Install Python**: Download and install Python from [python.org](https://www.python.org/downloads/). Ensure you check the box that says "Add Python to PATH" during installation.
2. **Update Pip**: Ensure `pip` (Python's package installer) is up to date:
   ```bash
   python -m pip install --upgrade pip
   ```
3. **Install Pillow**: The script uses the `Pillow` library for image processing. Install it by running:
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
- **`MAX_RENDER_WIDTH`**: The safe horizontal limit for the certificate page (defaults to `3000`). If a name exceeds this width, it will automatically scale down.

## Sizing & Scaling Behavior
- Standard names will render at the full **300 px** size.
- Long names will automatically shrink to fit within the `MAX_RENDER_WIDTH` limit (e.g., `"Treksi Joy Mahabang Pangalan Test"` automatically scales down to `184px`).
- Text is perfectly centered horizontally and vertically using the specified bounding box coordinates.
