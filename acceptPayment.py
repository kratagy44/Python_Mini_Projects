

import qrcode
import re
from PIL import Image, ImageDraw, ImageFont
import os

def validate_upi_id(upi_id):
    """Basic UPI ID format validation (username@bank)"""
    pattern = r'^[\w.\-]+@[\w]+$'
    return re.match(pattern, upi_id) is not None

def build_upi_url(upi_id, name, amount, note):
    """Build a standard UPI deep-link URL"""
    name_encoded = name.replace(" ", "%20")
    note_encoded = note.replace(" ", "%20")
    return (
        f"upi://pay"
        f"?pa={upi_id}"
        f"&pn={name_encoded}"
        f"&am={amount}"
        f"&cu=INR"
        f"&tn={note_encoded}"
    )

def generate_qr(url):
    """Generate a QR code image from a URL"""
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # High error correction
        box_size=8,
        border=3,
    )
    qr.add_data(url)
    qr.make(fit=True)
    return qr.make_image(fill_color="black", back_color="white").convert("RGB")

def add_label(img, label, subtitle=""):
    """Add a centered label below the QR code image"""
    label_height = 60 if subtitle else 40
    new_img = Image.new("RGB", (img.width, img.height + label_height), "white")
    new_img.paste(img, (0, 0))

    draw = ImageDraw.Draw(new_img)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
        small_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
    except:
        font = ImageFont.load_default()
        small_font = font

    # Draw label
    bbox = draw.textbbox((0, 0), label, font=font)
    text_w = bbox[2] - bbox[0]
    draw.text(((img.width - text_w) // 2, img.height + 6), label, fill="black", font=font)

    # Draw subtitle (UPI ID)
    if subtitle:
        bbox2 = draw.textbbox((0, 0), subtitle, font=small_font)
        text_w2 = bbox2[2] - bbox2[0]
        draw.text(((img.width - text_w2) // 2, img.height + 32), subtitle, fill="gray", font=small_font)

    return new_img

def combine_images(images, labels, padding=20):
    """Combine multiple QR images side by side with padding"""
    labeled = [add_label(img, lbl, upi_id) for img, lbl in zip(images, labels)]
    total_width = sum(img.width for img in labeled) + padding * (len(labeled) + 1)
    max_height = max(img.height for img in labeled) + padding * 2

    combined = Image.new("RGB", (total_width, max_height), "#f5f5f5")
    x_offset = padding
    for img in labeled:
        y_offset = (max_height - img.height) // 2
        combined.paste(img, (x_offset, y_offset))
        x_offset += img.width + padding

    return combined

def add_title_bar(image, title):
    """Add a title bar at the top of the combined image"""
    bar_height = 50
    final = Image.new("RGB", (image.width, image.height + bar_height), "#1a1a2e")
    final.paste(image, (0, bar_height))

    draw = ImageDraw.Draw(final)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
    except:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), title, font=font)
    text_w = bbox[2] - bbox[0]
    draw.text(((image.width - text_w) // 2, (bar_height - (bbox[3] - bbox[1])) // 2),
            title, fill="white", font=font)
    return final


# ── Main ──────────────────────────────────────────────────────────────────────

print("=" * 45)
print("       UPI QR Code Generator")
print("=" * 45)

# Collect inputs
upi_id = input("\nEnter your UPI ID (e.g. name@upi): ").strip()

if not validate_upi_id(upi_id):
    print("❌ Invalid UPI ID format. Expected format: username@bank")
    exit(1)

name   = input("Enter recipient name              : ").strip() or "Recipient"
amount = input("Enter amount (leave blank for any): ").strip() or ""
note   = input("Enter payment note                : ").strip() or "Payment"

# App-specific URLs
# All use the same UPI standard; labels differentiate them visually
apps = {
    "PhonePe":   build_upi_url(upi_id, name, amount, note),
    "Google Pay": build_upi_url(upi_id, name, amount, note),
    "Paytm":     build_upi_url(upi_id, name, amount, note),
}

print("\n⏳ Generating QR codes...")

# Generate individual QR images
qr_images = []
saved_files = []

for app_name, url in apps.items():
    img = generate_qr(url)
    filename = f"{app_name.lower().replace(' ', '_')}_qr.png"
    img.save(filename)
    saved_files.append(filename)
    qr_images.append(img)
    print(f"  ✅ {app_name} QR saved → {filename}")

# Build combined image
title = f"UPI Payment QR — {name}  |  ₹{amount if amount else 'Any'}"
combined = combine_images(qr_images, list(apps.keys()))
combined = add_title_bar(combined, title)
combined.save("all_upi_qr.png")
print(f"\n  ✅ Combined QR saved  → all_upi_qr.png")

# Display
print("\n📂 Opening combined QR image...")
combined.show()
print("\nDone! ✓")
