import hashlib

def calculate_hash(filePath):
    sha256_block = hashlib.sha256()
    try:
        with open(filePath, 'rb') as file:
            dataBlock = file.read(65536)
            
            while dataBlock:
                sha256_block.update(dataBlock) 
                dataBlock = file.read(65536) 
        
        return sha256_block.hexdigest() 
    except Exception as e:
        print(f"Error: {e}")
        return None

