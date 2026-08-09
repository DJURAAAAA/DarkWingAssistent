from pathlib import Path
import shutil
import os

functions = ["open", "create", "delete", "move", "rename", "copy"]


def find_directory_path(directoryName, start_dir="C:\\"):
    print(f"Searching for folder '{directoryName}'...")
    directoryName_lower = directoryName.lower()
    for root, dirs, files in os.walk(start_dir):
        # Skip restricted system folders to prevent errors and speed up execution
        dirs[:] = [d for d in dirs if d not in ['System Volume Information', '$RECYCLE.BIN', 'Windows']]
        for d in dirs:
            if d.lower() == directoryName_lower:
                return os.path.join(root, d)

    print(f"'{directoryName}' not found.")
    return None


def getKeyAction(userCommands):
    for command in userCommands.lower().split(" "):
        for func in functions:
            if command == func:
                return func
    return None


def openFolder(folder_path):
    path = Path(folder_path)
    print(f"\n--- Contents of folder: {path.name} ---")
    for item in path.iterdir():
        item_type = "[FOLDER]" if item.is_dir() else "[FILE]"
        print(f"{item_type} {item.name}")


def createFolder(userInput):
    folder_name = userInput.partition("create")[2].strip()
    Path(folder_name).mkdir(parents=True, exist_ok=True)
    print(f"SUCCESSFULLY CREATED FOLDER: {folder_name}")


def deleteFolder(folder_path):
    path = Path(folder_path)
    if path.exists() and path.is_dir():
        shutil.rmtree(path)
        print(f"SUCCESSFULLY DELETED FOLDER: {path}")


def copyFolder(sourceFolder, destinationFolder):
    source = Path(sourceFolder)
    destination = Path(destinationFolder)
    shutil.copytree(source, destination, dirs_exist_ok=True)
    print("SUCCESSFULLY COPIED FOLDER!")


def renameFolder(oldNamePath, newNamePath):
    folder_path = Path(oldNamePath)
    new_path = folder_path.with_name(newNamePath)
    folder_path.rename(new_path)
    print("SUCCESSFULLY RENAMED FOLDER!")


def moveFolder(startPosition, folderName, targetDirName):
    source = Path(startPosition)
    destination = Path.home() / targetDirName / folderName
    print(f"Source: {source}")
    print(f"Destination: {destination}")

    destination.parent.mkdir(parents=True, exist_ok=True)

    if source.exists():
        os.chmod(source, 0o777)
    if destination.exists():
        os.chmod(destination, 0o777)

    # Moves the entire folder directory structure
    shutil.move(str(source), str(destination))
    print("SUCCESSFULLY MOVED FOLDER!")


def actionStateFolder(text):
    action = getKeyAction(text)
    if not action:
        print("No valid action found.")
        return

    if action == "open":
        target = text.partition("open")[2].strip()
        openFolder(find_directory_path(target))

    elif action == "create":
        createFolder(text)

    elif action == "delete":
        target = text.partition("delete")[2].strip()
        deleteFolder(find_directory_path(target))

    elif action == "copy":
        left, _, right = text.partition("to")
        source_folder = left.partition("copy")[2].strip()
        src_path = find_directory_path(source_folder)
        dest_path = Path.home() / right.strip() / source_folder
        copyFolder(src_path, dest_path)

    elif action == "rename":
        left, _, right = text.partition("to")
        target_folder = left.partition("rename")[2].strip()
        renameFolder(find_directory_path(target_folder), right.strip())

    elif action == "move":
        left, _, right = text.partition("to")
        folder_name = left.partition("move")[2].strip()
        folder_path = find_directory_path(folder_name)
        if folder_path:
            moveFolder(folder_path.strip(), folder_name, right.strip())



text = "move proba123 to Desktop"
actionStateFolder(text)
