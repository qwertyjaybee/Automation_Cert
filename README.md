# Certificate Generation Automation (Quattrocento-Bold)

This script automates the process of extracting full names and email addresses from a evaluation CSV file and generating custom certificates by writing names onto a template image.

## Setup & Prerequisites

//-- Install Font --//
    https://fonts.google.com/specimen/Quattrocento?preview.script=Latn

//-- To run this script, you will need **Python** installed on your system.--//

1. **Install Python**: Download and install Python from [python.org](https://www.python.org/downloads/). Ensure you check the box that says "Add Python to PATH" during installation.
2. **Update Pip**: Ensure `pip` (Python's package installer) is up to date:
   ```bash
   python -m pip install --upgrade pip
   ```
3. **Install Pillow**: The script uses the `Pillow` library for image processing. Install it by running:
   ```bash
   pip install Pillow
   ```
3. **Install dotenv**
   ```bash
   python -m pip install python-dotenv
   ```

## How to Run
Execute the following command in your terminal:

### For Certificate Generation:
```bash
python generate_certificates.py
```

### For Certificate Distribution:
```bash
python send_certificates.py
```

## Configuration
You can customize settings directly in the python scripts.

### For Certificate Generation:
- **`CSV_PATH`**: Path to the source CSV file.
- **`TEMPLATE_PATH`**: Path to the certificate template image.  
- **`OUTPUT_DIR`**: Directory where generated certificates are saved.
- **`X`, `Y`, `W`, `H`**: Bounding box coordinates for name placement centering (currently set to `X: 825, Y: 2321, W: 4775, H: 300`).
- **`FONT_NAME`**: TrueType font to use. Defaults to `"Quattrocento-Bold.ttf"`.
- **`FONT_COLOR`**: #f8e688.
- **`MAX_FONT_SIZE`**: The regular starting font size (set to `350`).
- **`MAX_RENDER_WIDTH`**: The safe horizontal limit for the certificate page (defaults to `3000`). If a name exceeds this width, it will automatically scale down.