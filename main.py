from fim import Storage 
import fim
import sys
import os


def run_integrity_check(targetDir):
    currentHash = {}
    allFiles = fim.get_all_file_paths(targetDir)
    
    for file_path in allFiles:
        currentHash[file_path] = fim.calculate_hash(file_path)

    storage = Storage(currentHash)

    if storage.check_if_file_empty():
        print("First Run detected. Registering the program as a Startup and creating the data file for your device")
        fim.register_startup(os.name)
        storage.save_new_data()
    else:
        storage.check_for_modification()


if __name__ == "__main__":
    target = sys.argv[1]
    # target = r"C:\Windows\System32\drivers\etc" if os.name == "nt" else "/etc/"
    if os.path.isdir(target):
        run_integrity_check(target)  
    else:
        print("You idiot, path is wrong.")
    
        
