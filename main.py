from src import hasher
from src import crawler
from src import storage
import sys
import os


def run_integrity_check(targetDir):
    currentHash = {}
    allFiles = crawler.get_all_file_paths(targetDir)
    
    for file_path in allFiles:
        currentHash[file_path] = hasher.calculate_hash(file_path)

    if storage.check_if_file_empty():
        print("First Run detected. Registering the program as a Startup and creating the data file for your device")
        storage.register_startup(os.name)
        storage.save_new_data(currentHash)
    else:
        storage.check_for_modification(currentHash)


if __name__ == "__main__":
    target = sys.argv[1]
    # target = r"C:\Windows\System32\drivers\etc" if os.name == "nt" else "/etc/"
    if os.path.isdir(target):
        run_integrity_check(target)  
    else:
        print("You idiot, path is wrong.")
    
        
