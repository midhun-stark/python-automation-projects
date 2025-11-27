import os
from PIL import Image

def resize_and_convert(folder_path, output_size=(800, 800), output_format="jpg"):
    try:
        files = os.listdir(folder_path)
        for file in files:
            file_path = os.path.join(folder_path, file)

            if os.path.isfile(file_path):
                name, ext = os.path.splitext(file)

                try:
                    img = Image.open(file_path)
                    img = img.resize(output_size)

                    new_name = f"{name}_resized.{output_format}"
                    new_path = os.path.join(folder_path, new_name)

                    img.save(new_path, output_format.upper())
                    print(f"Processed: {file} → {new_name}")

                except Exception:
                    pass  # skip non-image files

        print("\n All images resized and converted!")

    except Exception as e:
        print(f"Error: {e}")

folder = input("Enter folder path: ")
width = int(input("Enter width (e.g., 800): "))
height = int(input("Enter height (e.g., 800): "))
format_choice = input("Enter output format (jpg/png): ")

resize_and_convert(folder, (width, height), format_choice)
