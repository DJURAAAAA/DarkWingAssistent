from pathlib import Path
import shutil
import os
functions = ["open" , "create" , "delete" , "move" , "rename" , "copy"]
#full_path = Path(folder_name).resolve()
def find_file_path(filename, start_dir="C:\\"):
    print(f"Searching for '{filename}'...")
    filename_lower = filename.lower()

    for root, dirs, files in os.walk(start_dir):
        # Skip restricted system folders to prevent errors and speed up execution
        dirs[:] = [d for d in dirs if d not in ['System Volume Information', '$RECYCLE.BIN', 'Windows']]

        # 1. Check files first
        for file in files:
            if file.lower() == filename_lower:
                return os.path.join(root, file)

    print(f"'{filename}' not found.")
    return None  # Return None if nothing was found after checking everything


def getKeyAction(userCommands):
    for command in userCommands.lower().split(" "):
        for func in functions:
            if command == func:
                return func
    return None
def openFile(file_path):
    with Path(file_path).open(mode="r" , encoding="utf-8") as f:
        content = f.read()
        print(content)


def deleteFile(file_name):
    Path(file_name).unlink()

def copyFile(sourceFile , destinationFile):
    source = Path(sourceFile)
    destination = Path(destinationFile)
    shutil.copy2(source, destination)

def renameFile(oldNamePath , newNamePath):
    file_path = Path(oldNamePath)
    new_path = file_path.with_name(newNamePath)

    file_path.rename(new_path)

def moveFile(startPosition, fileName , directoryName):
    source = Path(startPosition)
    destination = Path.home() / directoryName / fileName
    print(source)
    print(destination)
    # Ensure the destination directory exists before moving
    destination.parent.mkdir(parents=True, exist_ok=True)
    if source.exists():
        os.chmod(source, 0o777)

        # Clear destination file permissions if it already exists and is locked
    if destination.exists():
        os.chmod(destination, 0o777)

    source.replace(destination)
    print("SUCCESSFULLY MOVED !")

def createFile(userInput): #file name
    Path(userInput.partition("create")[2].strip()).touch()

text = "move proba123.txt to Desktop"
def actionStateFile(text):
    action = getKeyAction(text)
    if action == "open":
        openFile(find_file_path(text.partition("open")[2].strip()))
    elif action == "delete":
        deleteFile(find_file_path(text.partition("delete")[2].strip()))
    elif action == "copy":
        copyFile(find_file_path(text.partition("copy")[2].strip()) , find_file_path(text.partition("to")[2].strip()))
    elif action == "rename":
        renameFile(find_file_path(text.partition("rename")[2].strip()) , text.partition("to")[2].strip())
    elif action == "move":
        left , _ , right = text.partition("to")
        filePath = find_file_path(left.partition("move")[2].strip())
        print(filePath)
        moveFile(filePath.strip() , left.partition("move")[2].strip() , right.strip())

actionStateFile(text)

