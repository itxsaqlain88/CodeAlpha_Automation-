import os
import shutil

def move_jpg_files(source_folder, destination_folder):
    if not os.path.exists(source_folder):
        print("Source folder does not exist:", source_folder)
        return

    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)
        print("Created destination folder:", destination_folder)

    moved_count = 0

    for filename in os.listdir(source_folder):
        if filename.lower().endswith(".jpg") or filename.lower().endswith(".jpeg"):
            src_path = os.path.join(source_folder, filename)
            dest_path = os.path.join(destination_folder, filename)

            shutil.move(src_path, dest_path)
            print(f"Moved: {filename}")
            moved_count += 1

    if moved_count == 0:
        print("No .jpg files found in the source folder.")
    else:
        print(f"\nDone! Moved {moved_count} file(s) to {destination_folder}")


if __name__ == "__main__":
    source = input("Enter source folder path: ")
    destination = input("Enter destination folder path: ")
    move_jpg_files(source, destination)
