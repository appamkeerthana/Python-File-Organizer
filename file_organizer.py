import os
import shutil

folder_path = "Test_Files"

file_types = {
    ".pdf": "PDFs",
    ".txt": "Text Files",
    ".jpg": "Images",
    ".png": "Images",
    ".py": "Python Files",
    ".docx": "Documents"
}

for folder in list(file_types.values()) + ["Others"]:
    folder_path_new = os.path.join(folder_path, folder)
    os.makedirs(folder_path_new, exist_ok=True)

files = os.listdir(folder_path)

for file in files:
    file_path = os.path.join(folder_path, file)

    if os.path.isfile(file_path):
        extension = os.path.splitext(file)[1].lower()
        print(file, "->", extension)

for file in files:
    source = os.path.join(folder_path, file)

    if os.path.isfile(source):
        extension = os.path.splitext(file)[1].lower()

        if extension in file_types:
            folder = file_types[extension]
        else:
            folder = "Others"

        destination = os.path.join(folder_path, folder, file)

        shutil.move(source, destination)

        print(file, "moved to", folder)

print("File organization completed!")