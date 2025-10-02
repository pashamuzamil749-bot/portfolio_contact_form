import os
from PIL import Image

def resize_images(input_folder, output_folder, size=(800, 600), output_format="JPEG"):
    if not os.path.exists(input_folder):
        print(f" Input folder not found: {input_folder}")
        return
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    for filename in os.listdir(input_folder):
        filepath = os.path.join(input_folder, filename)
        if filename.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tiff")):
            try:
                with Image.open(filepath) as img:
                    img_resized = img.resize(size)
                    base_name = os.path.splitext(filename)[0]
                    new_filename = f"{base_name}.{output_format.lower()}"
                    save_path = os.path.join(output_folder, new_filename)
                    img_resized.save(save_path, output_format)
                    print(f" Saved: {save_path}")
            except Exception as e:
                print(f" Error processing {filename}: {e}")

if __name__ == "__main__":
    input_folder = r"C:\Users\saipa\Pictures\my_images"
    output_folder = r"C:\Users\saipa\Pictures\resized"
    resize_images(input_folder, output_folder, size=(500, 500), output_format="PNG")
