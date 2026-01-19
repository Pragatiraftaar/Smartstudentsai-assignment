import os
import shutil
import sys

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".rar", ".tar"]
}

def organize_files(folder_path):
    if not os.path.exists(folder_path):
        print("❌ Folder does not exist.")
        return

    script_name = os.path.basename(__file__)
    files_moved = False

    for file in os.listdir(folder_path):
        # 🔒 Skip the running script itself
        if file == script_name:
            continue

        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):
            moved = False
            for category, extensions in FILE_TYPES.items():
                if file.lower().endswith(tuple(extensions)):
                    category_path = os.path.join(folder_path, category)
                    os.makedirs(category_path, exist_ok=True)
                    shutil.move(file_path, os.path.join(category_path, file))
                    print(f"✅ Moved {file} → {category}")
                    moved = True
                    files_moved = True
                    break

            if not moved:
                other_path = os.path.join(folder_path, "Others")
                os.makedirs(other_path, exist_ok=True)
                shutil.move(file_path, os.path.join(other_path, file))
                print(f"📁 Moved {file} → Others")
                files_moved = True

    if not files_moved:
        print("ℹ️ No files to organize.")

def main():
    if len(sys.argv) != 2:
        print("Usage: python file_organizer.py <folder_path>")
        return

    organize_files(sys.argv[1])

if __name__ == "__main__":
    main()
