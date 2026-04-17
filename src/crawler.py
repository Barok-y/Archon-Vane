import os


def get_all_file_paths(rootDir):
    fileList = []
    for root,dir,files in os.walk(rootDir):
        for filename in files:
            full_path = os.path.join(root, filename)
            fileList.append(full_path)
    
    return fileList

