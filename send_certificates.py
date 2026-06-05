import os
import csv
import re
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from dotenv import load_dotenv

load_dotenv()  # Load variables from .env

# --- SMTP CONFIGURATION (loaded from .env) ---
SMTP_HOST     = os.getenv("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT     = int(os.getenv("SMTP_PORT", 587))
SENDER_EMAIL  = os.getenv("SENDER_EMAIL")
SENDER_NAME   = os.getenv("SENDER_NAME", "Organizer")
APP_PASSWORD  = os.getenv("APP_PASSWORD")

# --- FILE PATHS ---
CSV_PATH   = "pre-req/Evaluation_Form.csv"
OUTPUT_DIR = "output_certificates"


def sanitize_filename(name):
    """
    Mirror of the same function used in generate_certificates.py —
    removes characters that are invalid in file names.
    """
    return re.sub(r'[\\/*?:"<>|]', "", name).strip()


def build_email(recipient_email: str, recipient_name: str, cert_path: str) -> MIMEMultipart:
    """Compose the email with the certificate attached."""
    msg = MIMEMultipart()
    msg["From"]    = f"{SENDER_NAME} <{SENDER_EMAIL}>"
    msg["To"]      = recipient_email
    msg["Subject"] = "Certificate of Participation"

    body = (
        f"Dear {recipient_name.title()},<br><br>"
        "On behalf of the organizing committee, we would like to extend our heartfelt gratitude for being part of <b>Interlink 2026</b>. Your presence, participation, and engagement greatly contributed to the success of the event, and we truly appreciate the time and effort you shared with us throughout the program.<br><br>"
        "We hope that the sessions, discussions, and activities provided you with valuable insights, meaningful experiences, and new connections that will inspire you in your academic and professional journey.<br><br>"
        "Attached to this email is your <i><b>Certificate of Participation</b></i>. Kindly download and keep a copy for your reference.<br><br>"
        "Please note that the name reflected on your certificate was based on the information provided during the evaluation form. Should you notice any errors or concerns regarding your certificate, feel free to contact us and we will gladly assist you.<br><br>"
        "Once again, thank you for being part of Interlink 2026. We sincerely hope to see you again in our future events!<br><br>"
        f"Best regards,<br>Interlink 2026 Organizing Committee"
    )
    msg.attach(MIMEText(body, "html"))

    # --- Attach the certificate image ---
    with open(cert_path, "rb") as f:
        part = MIMEBase("application", "octet-stream")
        part.set_payload(f.read())

    encoders.encode_base64(part)
    part.add_header(
        "Content-Disposition",
        "attachment",
        filename=os.path.basename(cert_path),
    )
    msg.attach(part)

    return msg


def main():
    # --- Pre-flight checks ---
    if not os.path.exists(CSV_PATH):
        print(f"[ERROR] CSV file not found: '{CSV_PATH}'")
        return

    if not os.path.exists(OUTPUT_DIR):
        print(f"[ERROR] Output directory not found: '{OUTPUT_DIR}'")
        return

    sent_count    = 0
    skipped_count = 0

    print("Connecting to SMTP server (smtp.gmail.com:587)...")

    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=30) as smtp:
            smtp.ehlo()
            smtp.starttls()
            smtp.ehlo()
            smtp.login(SENDER_EMAIL, APP_PASSWORD)
            print(f"Authenticated as: {SENDER_NAME} <{SENDER_EMAIL}>\n")

            with open(CSV_PATH, mode="r", encoding="utf-8") as f:
                reader = csv.DictReader(f)

                # Strip any stray whitespace from header names
                reader.fieldnames = [h.strip() for h in reader.fieldnames]

                for row_num, row in enumerate(reader, start=2):
                    email     = row.get("Email",     "").strip()
                    full_name = row.get("Full Name", "").strip()

                    # Skip rows with missing data
                    if not full_name:
                        print(f"[Row {row_num}] Skipped — Full Name is empty.")
                        skipped_count += 1
                        continue

                    if not email:
                        print(f"[Row {row_num}] Skipped — Email is empty for '{full_name}'.")
                        skipped_count += 1
                        continue

                    # Build the expected certificate filename
                    # (mirrors generate_certificates.py logic exactly)
                    safe_name     = sanitize_filename(full_name.upper())
                    cert_filename = f"{safe_name}.png"
                    cert_path     = os.path.join(OUTPUT_DIR, cert_filename)

                    if not os.path.exists(cert_path):
                        print(
                            f"[Row {row_num}] Certificate not found for '{full_name}'"
                            f" (looked for: {cert_filename}) — skipping."
                        )
                        skipped_count += 1
                        continue

                    # Send the email
                    print(f"[Row {row_num}] Sending to {full_name} <{email}> ...")
                    try:
                        msg = build_email(email, full_name, cert_path)
                        smtp.sendmail(SENDER_EMAIL, email, msg.as_string())
                        print(f"         Email sent.")

                        # Delete the certificate after successful send
                        os.remove(cert_path)
                        print(f"         Deleted: {cert_filename}")

                        sent_count += 1

                    except smtplib.SMTPRecipientsRefused as e:
                        print(f"         Recipient refused ({email}): {e}")
                        skipped_count += 1
                    except Exception as e:
                        print(f"         Failed to send to {email}: {e}")
                        skipped_count += 1

    except smtplib.SMTPAuthenticationError:
        print("[ERROR] Authentication failed. Check your email address and app password.")
        return
    except smtplib.SMTPConnectError as e:
        print(f"[ERROR] Could not connect to SMTP server: {e}")
        return
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")
        return

    print("\n" + "=" * 40)
    print(f"  Done!  Sent: {sent_count}  |  Skipped: {skipped_count}")
    print("=" * 40)


if __name__ == "__main__":
    main()
