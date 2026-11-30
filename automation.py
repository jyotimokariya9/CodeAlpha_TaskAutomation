
import os
import shutil

source_folder = "source_images"
destination_folder = "organized_images"

# Create destination folder if it doesn't exist
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

# Get all files from source folder
files = os.listdir(source_folder)

moved_count = 0

for file in files:

    if file.lower().endswith((".jpg", ".jpeg", ".png")):

        source_path = os.path.join(source_folder, file)
        destination_path = os.path.join(destination_folder, file)

        shutil.move(source_path, destination_path)

        print(f"Moved: {file}")
        moved_count += 1

print("\nAutomation Completed!")
print("Total JPG files moved:", moved_count)
