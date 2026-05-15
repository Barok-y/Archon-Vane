import os
import subprocess
import sys 
import hashlib


def register_startup(arch):
    if arch == "nt":
        script_path = os.path.abspath(sys.argv[0])
        task_name = "FileIntegrityMonitor"
        cmd = f'schtasks /create /tn "{task_name}" /tr "pythonw.exe {script_path}" /sc onlogon /f'
        subprocess.run(cmd, shell=True) 
    else:
        home = os.path.expanduser("~")
        service_path = os.path.join(home, ".config/systemd/user/fim.service")
        script_path = os.path.abspath(sys.argv[0])
        
        unit_content = f"""[Unit]
Description=FIM Startup Service

[Service]
ExecStart=/usr/bin/python3 {script_path}
Restart=always

[Install]
WantedBy=default.target
"""
        os.makedirs(os.path.dirname(service_path), exist_ok=True)
        with open(service_path, "w") as f:
            f.write(unit_content)
        try:
            subprocess.run(["systemctl", "--user", "enable", "fim.service"], check=True)
        except subprocess.CalledProcessError as e:
            print(f"Failed to enable the Service. Error : {e}") 


def calculate_hash(file_path):
    sha256_block = hashlib.sha256()
    try:
        with open(file_path, 'rb') as file:
            dataBlock = file.read(65536)
            
            while dataBlock:
                sha256_block.update(dataBlock) 
                dataBlock = file.read(65536) 
        
        return sha256_block.hexdigest() 
    except Exception as e:
        print(f"Error: {e}")
        return None


def get_all_file_paths(root_dir):
    fileList = []
    for root,dir,files in os.walk(root_dir):
        for filename in files:
            full_path = os.path.join(root, filename)
            fileList.append(full_path)
    
    return fileList


class Storage:
    def __init__(self, hash_list: dict[str, str]):
        self.hash_list = hash_list

    
    def is_file_empty(self):
        try:
            return os.path.getsize("data.txt") == 0
        except PermissionError:
            print(f"Internal problem in the data file")
            return None
        except FileNotFoundError:
            return True


    def save_new_data(self):
        try:
            with open("data.txt", 'w') as file:
                for filename,hashed in self.hash_list.items():
                        file.write(f"{filename},{hashed}\n")
            return True
        except PermissionError:
            print("Permission error while opening the file")
            return None
        except Exception:
            print("Error while saving the hashed file")
            return None


    def check_for_modification(self):
        stored_list = {}
        try:
            with open("data.txt",'r') as file:
                for line in file:
                    line = line.strip()
                    stored_list[line.split(',')[0]] = line.split(',')[1]
            current_paths = []
            for fileP,hashed in self.hash_list.items():
                current_paths.append(fileP)
                
                if fileP in stored_list:
                    if hashed != stored_list[fileP]:
                        print(f"File: {fileP} has been MODIFIED!")
                        stored_list[fileP] = hashed
                else:
                    print(f"File: {fileP} is newly CREATED!")
                    stored_list[fileP] = hashed
            deleted_files = [path for path in stored_list if path not in current_paths]
            for path in deleted_files:
                print(f"File: {path} has been DELETED!")
                del stored_list[path]
            with open("data.txt", 'w') as file:
                for filePath,hashed in stored_list.items():
                    file.write(f"{filePath},{hashed}\n")
            return True 
        except PermissionError:
            print("Permission error while opening the file")
            return None
        except Exception:
            print("Error while saving the hashed file")
            return None


def run_integrity_check(target_dir):
    current_hash = {}
    all_files = get_all_file_paths(target_dir)
    
    for file_path in all_files:
        current_hash[file_path] = calculate_hash(file_path)

    storage = Storage(current_hash)

    if storage.is_file_empty():
        print("First Run detected. Registering the program as a Startup and creating the data file for your device")
        register_startup(os.name)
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

