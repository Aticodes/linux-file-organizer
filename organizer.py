import os
import shutil

# This script organizes files in a specified folder into subfolders based on their file types.

# Specify the folder you want to organize
folder = input("Enter the path of the folder you want to organize: ")

# Check if the specified folder exists
if not os.path.exists(folder):
    print("The specified folder does not exist.")
    exit()
# Get a list of all files in the specified folder
files = os.listdir(folder)

# Loop through each file in the folder and move them to their respective subfolders based on file type
for file in files:
    if file.endswith(".txt") or file.endswith(".pdf"):
        folder_name = "Documents"
    elif file.endswith(".jpg") or file.endswith(".png"):
        folder_name = "Images"
    elif file.endswith(".mp3") or file.endswith(".wav"):
        folder_name = "Audio"
    elif file.endswith(".mp4") or file.endswith(".avi"):
        folder_name = "Videos"
    else:
        folder_name = "Others"

# Create the destination folder if it doesn't exist
    destination = os.path.join(folder, folder_name)

# Create the destination folder if it doesn't exist
    if not os.path.exists(destination):
        os.mkdir(destination)

# Move the file to the destination folder
    source = os.path.join(folder, file)
    target = os.path.join(destination, file)
    
# Move the file to the destination folder
    shutil.move(source, target)

print("Files have been organized into respective folders.")