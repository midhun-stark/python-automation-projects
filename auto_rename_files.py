import os

def bulk_rename(folder_path, prefix="", suffix="", start_number=1):
    try:
        files = os.listdir(folder_path)
        files = [f for f in files if os.path.isfile(os.path.join(folder_path, f))]

        for index, file in enumerate(files, start=start_number):
            name, ext = os.path.splitext(file)

            new_name = f"{prefix}{index}{suffix}{ext}"
            old_path = os.path.join(folder_path, file)
            new_path = os.path.join(folder_path, new_name)

            os.rename(old_path, new_path)
            print(f"Renamed: {file} → {new_name}")

        print("\n All files renamed successfully!")

    except Exception as e:
        print(f"Error: {e}")



folder = input("Enter the folder path: ")
prefix = input("Enter prefix (leave empty if none): ")
suffix = input("Enter suffix (leave empty if none): ")
start = input("Enter starting number (default=1): ")

if start.strip() == "":
    start = 1
else:
    start = int(start)

bulk_rename(folder, prefix=prefix, suffix=suffix, start_number=start)
