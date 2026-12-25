import os
import shutil

source = os.path.expanduser("~/Downloads")

folders = {
    "Images": [".jpg", ".jpeg", ".png"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"],
    "Music": [".mp3", ".wav"]
}

for folder in folders:
    path = os.path.join(source, folder)
    os.makedirs(path, exist_ok=True)

for file in os.listdir(source):
    file_path = os.path.join(source, file)

    if os.path.isfile(file_path):
        for folder, extensions in folders.items():
            if file.lower().endswith(tuple(extensions)):
                destination = os.path.join(source, folder)
                shutil.move(file_path, destination)
                print(file, "moved to", folder)
                break

print("File organization completed!")