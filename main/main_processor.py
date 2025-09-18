# main_processor.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
from typing import List

app = FastAPI()

class FolderPath(BaseModel):
    absolutePath: str
    folderName: str

@app.post("/scan-folder")
def scan_folder(folder_path: FolderPath):
    absolute_path = folder_path.absolutePath

    if not os.path.isdir(absolute_path):
        raise HTTPException(status_code=400, detail="Invalid directory path.")

    file_list = []
    print(f"got the path {absolute_path}")
    # Walk through the directory and get all relative file paths
    for root, dirs, files in os.walk(absolute_path):
        for file in files:
            full_path = os.path.join(root, file)
            # Create a relative path from the provided absolute path
            relative_path = os.path.relpath(full_path, start=absolute_path)
            file_list.append(relative_path)

    print(f"✅ Scanned '{absolute_path}'. Found {len(file_list)} files.")

    # Return the list to the Manager
    return {
        "folderName": folder_path.folderName,
        "files": file_list
    }

if __name__ == "__main__":
    import uvicorn
    # Run on all interfaces, port 8002
    uvicorn.run(app, host="0.0.0.0", port=8002)