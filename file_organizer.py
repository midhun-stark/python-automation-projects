import os
import shutil

# Dictionary that maps file extensions to folder names
FILE_TYPES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif'],
    'Documents': ['.pdf', '.docx', '.txt', '.xlsx'],
    'Videos': ['.mp4', '.mkv', '.avi'],
    'Music': ['.mp3', '.wav'],
    'Archives': ['.zip', '.rar'],
    'Programming Files': ['.py', '.java', '.cpp', '.js', '.html', '.css']
}

def organize_files(folder_path):
    try:
        # Listing all files in the folder
        files = os.listdir(folder_path)

        for file in files:
            file_path = os.path.join(folder_path, file)

            # Skip that if it's a folder
            if os.path.isdir(file_path):
                continue

            # Extracting file extension
            _, ext = os.path.splitext(file)

            # Checking which category this file belongs to
            moved = False
            for category, extensions in FILE_TYPES.items():
                if ext.lower() in extensions:
                    category_path = os.path.join(folder_path, category)

                    # Createing folder if not exists
                    if not os.path.exists(category_path):
                        os.makedirs(category_path)

                    # Moving the file
                    shutil.move(file_path, os.path.join(category_path, file))
                    print(f"Moved: {file} → {category}/")
                    moved = True
                    break

            
            if not moved:
                other_path = os.path.join(folder_path, 'Others')
                if not os.path.exists(other_path):
                    os.makedirs(other_path)
                shutil.move(file_path, os.path.join(other_path, file))
                print(f"Moved: {file} → Others/")

        print("\n All files organized successfully!")

    except Exception as e:
        print(f"Error: {e}")

folder = input("Enter the folder path to organize: ")
organize_files(folder)
