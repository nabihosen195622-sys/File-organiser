import os
import shutil

# ১. কোন ফোল্ডারটি পরিষ্কার করতে চান? (এখানে ডট '.' মানে যে ফোল্ডারে স্ক্রিপ্টটি আছে)
# আপনি চাইলে পুরো পাথ দিতে পারেন। যেমন: r"C:\Users\YourName\Downloads"
target_folder = "." 

# ২. ফাইল এক্সটেনশন অনুযায়ী ফোল্ডারের নাম সেট করা
extensions = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".rar", ".7z"]
}

def organize_files():
    # টার্গেট ফোল্ডারের সব ফাইল চেক করা
    for filename in os.listdir(target_folder):
        file_path = os.path.join(target_folder, filename)

        # ফোল্ডার বা এই স্ক্রিপ্ট ফাইলটি নিজে হলে স্কিপ করবে
        if os.path.isdir(file_path) or filename == os.path.basename(__file__):
            continue

        # ফাইল এক্সটেনশন বের করা
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        moved = False
        for folder_name, ext_list in extensions.items():
            if ext in ext_list:
                # টার্গেট ফোল্ডারের ভেতরে সাব-ফোল্ডার তৈরি (যদি না থাকে)
                folder_path = os.path.join(target_folder, folder_name)
                os.makedirs(folder_path, exist_ok=True)

                # ফাইল মুভ করা
                shutil.move(file_path, os.path.join(folder_path, filename))
                print(f"Moved: {filename} -> {folder_name}/")
                moved = True
                break
        
        # যদি লিস্টে না থাকে, তাহলে 'Others' ফোল্ডারে পাঠাবে
        if not moved:
            other_folder = os.path.join(target_folder, "Others")
            os.makedirs(other_folder, exist_ok=True)
            shutil.move(file_path, os.path.join(other_folder, filename))
            print(f"Moved: {filename} -> Others/")

if __name__ == "__main__":
    print("Cleaning start...")
    organize_files()
    print("Done! All files organized.")