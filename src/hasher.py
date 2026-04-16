import hashlib

def calculate_hash(filePath):
    sha256_block = hashlib.sha256()
    try:
        with open(filePath, 'rb') as file:
            dataBlock = file.read(65536)
            
            while dataBlock:
                sha256_block.update(dataBlock) # 🔥 hashing
                dataBlock = file.read(65536) #taking small chunks
        
        return sha256_block.hexdigest() #we used this to change the raw data into a readable format
    except Exception as e:
        print(f"Error: {e}")
        return None