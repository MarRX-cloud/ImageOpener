import os
import subprocess
from PIL import Image
import sys

def open_image():
    """Opens an image stored in the same folder as this script."""

    # Get the directory where this script/executable is located, if running as a PyInstaller executable, use the exe's directory
    
    if getattr(sys, 'frozen', False):

        # Running as a compiled executable

        script_dir = os.path.dirname(sys.executable)
    else:

        # Running as a Python script

        script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Look for image files with the name "image" in common formats

    possible_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp']
    image_path = None
    
    for ext in possible_extensions:
        temp_path = os.path.join(script_dir, f'image{ext}')
        if os.path.exists(temp_path):
            image_path = temp_path
            break
    
    if image_path is None:
        print("❌ Oops! No image file found with the name 'image' in this folder.")
        print(f"Looking in: {script_dir}")
        print("Please add an image file named 'image.jpg', 'image.png', etc. to this folder!")
        return
    
    try:

        # Open and display the image using the system default app.

        # This ensures animated GIFs play in the default viewer on Windows/macOS/Linux.

        print("Opening your gift...")
        if sys.platform.startswith('win'):
            
            # Use os.startfile on Windows to open with default associated app (will animate GIFs)

            os.startfile(image_path)
        else:

            # macOS: open, Linux: xdg-open

            opener = 'open' if sys.platform == 'darwin' else 'xdg-open'
            try:
                subprocess.run([opener, image_path], check=False)
            except Exception:

                # fallback to PIL if the system opener isn't available

                img = Image.open(image_path)
                img.show()

        print("Enjoy the surprise! ")
    except Exception as e:

        # Fallback: try PIL's show (may not animate GIFs depending on viewer)

        try:
            img = Image.open(image_path)    
            img.show()
            print("Enjoy the surprise (fallback)! ")
        except Exception as e2:
            print(f"Error opening image: {e2}")
            print("Make sure you have an image viewer installed on your system!")

if __name__ == "__main__":
    open_image()
