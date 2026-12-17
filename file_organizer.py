import os
import shutil

# File categories and their extensions
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov", ".flv", ".wmv"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".csv", ".pptx"],
    "Audio": [".mp3", ".wav", ".aac", ".flac", ".ogg"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp", ".json"]
}

def get_category(extension):
    for category, extensions in FILE_CATEGORIES.items():
        if extension.lower() in extensions:
            return category
    return "Others"

def organize_directory(target_dir):
    if not os.path.isdir(target_dir):
        print("Error: Diya gaya folder path exist nahi karta.")
        return

    moved_count = 0
    for item in os.listdir(target_dir):
        item_path = os.path.join(target_dir, item)
        
        # Skip folders and this script itself
        if os.path.isdir(item_path) or item == os.path.basename(__file__):
            continue
            
        _, extension = os.path.splitext(item)
        if not extension:
            continue
            
        category = get_category(extension)
        category_folder = os.path.join(target_dir, category)
        
        os.makedirs(category_folder, exist_ok=True)
        
        destination = os.path.join(category_folder, item)
        
        # Rename if a file with the same name already exists
        if os.path.exists(destination):
            base, ext = os.path.splitext(item)
            counter = 1
            while os.path.exists(os.path.join(category_folder, f"{base}_{counter}{ext}")):
                counter += 1
            destination = os.path.join(category_folder, f"{base}_{counter}{ext}")
            
        shutil.move(item_path, destination)
        print(f"Moved: {item} -> {category}/")
        moved_count += 1
        
    print(f"\nDone! Total {moved_count} files organize ki gayi hain.")

def cleanup_empty_folders(target_dir):
    removed_count = 0
    for root, dirs, _ in os.walk(target_dir, topdown=False):
        for folder in dirs:
            folder_path = os.path.join(root, folder)
            if not os.listdir(folder_path):
                os.rmdir(folder_path)
                print(f"Removed empty folder: {folder_path}")
                removed_count += 1
    print(f"Cleanup complete! Total {removed_count} empty folders delete kiye gaye.")

def main():
    print("=== Automated File Organizer & Cleanup Utility ===")
    target_dir = input("Us folder ka full path enter karein jise organize karna hai: ").strip().strip('"')
    
    organize_directory(target_dir)
    
    clean_choice = input("\nKya empty folders bhi clean/delete karne hain? (y/n): ").strip().lower()
    if clean_choice == "y":
        cleanup_empty_folders(target_dir)

if __name__ == "__main__":
    main()
