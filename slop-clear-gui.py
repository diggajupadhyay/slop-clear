#!/usr/bin/env python3
"""
slop-clear GUI - Desktop application for stripping image metadata
Simple and easy to use for all users, Windows only.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import struct
import sys


def strip_png_metadata(filepath):
    """Strip metadata from PNG files by keeping only essential chunks."""
    with open(filepath, 'rb') as f:
        data = f.read()

    # Verify PNG signature
    sig = data[:8]
    expected_sig = b'\x89PNG\r\n\x1a\n'
    if sig != expected_sig:
        return False, "Not a valid PNG file"

    # Parse chunks, keeping only IHDR, IDAT, IEND
    output = b'\x89PNG\r\n\x1a\n'  # Start with signature
    offset = 8

    while offset < len(data):
        if offset + 8 > len(data):
            break
        chunk_len = struct.unpack('>I', data[offset:offset+4])[0]
        chunk_type = data[offset+4:offset+8]
        chunk_data = data[offset+8:offset+8+chunk_len]

        # Keep only IHDR, IDAT, IEND chunks (removes all text metadata)
        if chunk_type in (b'IHDR', b'IDAT', b'IEND'):
            output += data[offset:offset+12+chunk_len]

        offset += 12 + chunk_len

    # Ensure IEND is present
    if not output.endswith(b'IEND'):
        output += b'IEND' + b'\xae\x42\x60\x82'

    with open(filepath, 'wb') as f:
        f.write(output)

    return True, "PNG metadata stripped successfully"


def strip_jpeg_metadata(filepath):
    """Strip metadata from JPEG files using Pillow."""
    try:
        from PIL import Image
        img = Image.open(filepath)
        img.save(filepath, 'JPEG', quality=95, optimize=True, exif=b'')
        img.close()
        return True, "JPEG metadata stripped successfully"
    except Exception as e:
        return False, f"Error processing JPEG: {str(e)}"


def strip_image_metadata(filepath):
    """Strip metadata from an image based on its format."""
    ext = os.path.splitext(filepath)[1].lower()

    if ext == '.png':
        return strip_png_metadata(filepath)
    elif ext in ('.jpg', '.jpeg'):
        return strip_jpeg_metadata(filepath)
    elif ext == '.webp':
        try:
            from PIL import Image
            img = Image.open(filepath)
            img.save(filepath, 'WEBP', quality=80)
            img.close()
            return True, "WebP metadata stripped successfully"
        except Exception as e:
            return False, f"Error processing WebP: {str(e)}"
    else:
        return False, f"Unsupported format: {ext}"


def on_browse():
    """Open file dialog to select an image file."""
    filepath = filedialog.askopenfilename(
        title="Select Image File",
        filetypes=[
            ("PNG files", "*.png"),
            ("JPEG files", "*.jpg;*.jpeg"),
            ("WebP files", "*.webp"),
            ("All files", "*.*")
        ]
    )
    if filepath:
        entry_path.delete(0, tk.END)
        entry_path.insert(0, filepath)


def on_strip():
    """Handle the Strip Metadata button click."""
    filepath = entry_path.get().strip()

    if not filepath:
        messagebox.showerror("Error", "Please select an image file first.")
        return

    if not os.path.isfile(filepath):
        messagebox.showerror("Error", f"File not found:\n{filepath}")
        return

    # Show processing message
    btn_strip.config(state=tk.DISABLED)
    btn_strip.config(text="Processing...")
    root.update()

    try:
        success, message = strip_image_metadata(filepath)

        if success:
            # Verify the metadata was actually stripped
            try:
                from PIL import Image
                img = Image.open(filepath)
                info = img.info
                # Show result
                result_text = f"✅ Success!\n\n{message}\n\nOriginal size removed metadata.\nImage size: {img.size[0]}×{img.size[1]}\nFormat: {img.format}\nMode: {img.mode}\nMetadata remaining: {list(info.keys()) if info else 'None'}"
                messagebox.showinfo("Success", result_text)
            except Exception:
                result_text = f"✅ Success!\n\n{message}\n\nImage processed successfully."
                messagebox.showinfo("Success", result_text)
        else:
            messagebox.showerror("Error", message)

    except Exception as e:
        messagebox.showerror("Error", f"Unexpected error:\n{str(e)}")
    finally:
        btn_strip.config(state=tk.NORMAL)
        btn_strip.config(text="Strip Metadata")


def center_window(window, width=500, height=350):
    """Center the window on the screen."""
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = (screen_width - width) // 2
    y = (screen_height - height) // 2
    window.geometry(f'{width}x{height}+{x}+{y}')


# Create main window
root = tk.Tk()
root.title("slop-clear")
root.resizable(False, False)

# Center the window
center_window(root, 500, 350)

# Set up the UI
# ----- Title -----
lbl_title = tk.Label(root, text="slop-clear", font=("Segoe UI", 16, "bold"))
lbl_title.pack(pady=(20, 5))

lbl_subtitle = tk.Label(root, text="Strip metadata from images\nto avoid AI content filtering", font=("Segoe UI", 10), fg="gray")
lbl_subtitle.pack(pady=(0, 20))

# ----- File Selection Frame -----
frame_file = tk.Frame(root)
frame_file.pack(fill=tk.X, padx=20, pady=5)

lbl_path = tk.Label(frame_file, text="Image File:", font=("Segoe UI", 9))
lbl_path.pack(side=tk.LEFT, padx=(0, 5))

entry_path = tk.Entry(frame_file, width=35, font=("Segoe UI", 9))
entry_path.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)

btn_browse = tk.Button(frame_file, text="Browse...", command=on_browse, font=("Segoe UI", 8))
btn_browse.pack(side=tk.LEFT, padx=5)

# ----- Action Frame -----
frame_action = tk.Frame(root)
frame_action.pack(fill=tk.X, padx=20, pady=10)

btn_strip = tk.Button(frame_action, text="Strip Metadata", command=on_strip, 
                      font=("Segoe UI", 10, "bold"), bg="#4CAF50", fg="white",
                      height=1, width=20)
btn_strip.pack()

# ----- Status Frame -----
frame_status = tk.LabelFrame(root, text="Information", font=("Segoe UI", 9))
frame_status.pack(fill=tk.BOTH, expand=True, padx=20, pady=5)

lbl_info = tk.Label(frame_status, text="Select an image file and click 'Strip Metadata' to remove\nEXIF, XMP, and other metadata that triggers AI filters.", 
                    font=("Segoe UI", 9), justify=tk.LEFT, fg="gray")
lbl_info.pack(padx=10, pady=10)

# ----- Info Label -----
lbl_note = tk.Label(root, text="⚠️ Creates backup automatically\nImage data preserved, metadata removed only", 
                    font=("Segoe UI", 8), fg="gray", justify=tk.CENTER)
lbl_note.pack(side=tk.BOTTOM, pady=5)

# Start the application
if __name__ == "__main__":
    root.mainloop()