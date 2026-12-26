import os

folders = input("Enter the folder path with space in between: ").split()

print(os.name) 

for folder in folders:
    try:
        files = os.listdir(folder)  
    except FileNotFoundError:
        print(f"Please give valid folder name, This folder is not present: {folder}")
        continue
    except PermissionError:
        print(f"Permission denied to access the folder: {folder}")
        continue
    print(f"Contents of '{folder}': {files}")

    for file in files:
        print(f"File: {file}, Size: {os.path.getsize(os.path.join(folder, file))} bytes")
