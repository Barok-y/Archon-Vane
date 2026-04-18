from fim import Storage 
import fim
import sys
import os


def run_integrity_check(target_dir):
    current_hash = {}
    all_files = fim.get_all_file_paths(target_dir)
    
    for file_path in all_files:
        current_hash[file_path] = fim.calculate_hash(file_path)

    storage = Storage(current_hash)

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
    
        
