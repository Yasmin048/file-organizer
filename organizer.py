import os
import shutil

folder_path = "files"

file_types = {
    "Images": [".png", ".jpg", ".jpeg"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Code": [".py", ".cs", ".java"],
}

def organize_files():
    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):
            ext = os.path.splitext(file)[1]

            for folder, extensions in file_types.items():
                if ext in extensions:

                    dest_folder = os.path.join(folder_path, folder)

                    if not os.path.exists(dest_folder):
                        os.makedirs(dest_folder)

                    shutil.move(file_path, os.path.join(dest_folder, file))
                    break

organize_files()

print("Files organized successfully.")