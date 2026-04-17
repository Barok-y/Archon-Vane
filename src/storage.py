import os
import subprocess
import sys 


def check_if_file_empty():
    try:
        return os.path.getsize("data.txt") == 0
    except PermissionError:
        print(f"Internal problem in the data file")
        return None
    except FileNotFoundError:
        return True


def save_new_data(hashList : dict):
    try:
        with open("data.txt", 'w') as file:
            for filename,hashed in hashList.items():
                    file.write(f"{filename},{hashed}\n")
        return True
    except PermissionError:
        print("Permission error while opening the file")
        return None
    except Exception:
        print("Error while saving the hashed file")
        return None


def check_for_modification(hashList : dict):
    stored_list = {}
    try:
        with open("data.txt",'r') as file:
            for line in file:
                line = line.strip()
                stored_list[line.split(',')[0]] = line.split(',')[1]
        current_paths = []
        for fileP,hashed in hashList.items():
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
        

def register_startup(arch="nt"):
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


