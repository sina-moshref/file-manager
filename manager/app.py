from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import asyncpg
import os
import aiohttp
from typing import List

# Database connection details
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://user_test:password_test@db:5432/mydb"
)

app = FastAPI()

# Pydantic models
class FolderPath(BaseModel):
    absolutePath: str
    folderName: str

class FileList(BaseModel):
    folderName: str
    files: List[str]

# Connect to database on startup
@app.on_event("startup")
async def startup():
    app.state.pool = await asyncpg.create_pool(DATABASE_URL)
    async with app.state.pool.acquire() as conn:
        # Create tables if they don't exist
        await conn.execute('''
            CREATE TABLE IF NOT EXISTS folders (
                id SERIAL PRIMARY KEY,
                name TEXT NOT NULL
            )
        ''')
        await conn.execute('''
            CREATE TABLE IF NOT EXISTS files (
                id SERIAL PRIMARY KEY,
                name TEXT NOT NULL,
                folder_id INTEGER REFERENCES folders(id)
            )
        ''')

@app.on_event("shutdown")
async def shutdown():
    await app.state.pool.close()

@app.post("/receive-folder-path")
async def receive_folder_path(folder_path: FolderPath):
    print(f"📁 Received path from Backend: {folder_path.absolutePath}")

    # URL of your main Python code running on the host machine
    MAIN_PYTHON_URL = "http://host.docker.internal:8002/scan-folder"

    async with aiohttp.ClientSession() as session:
        # Send the path to the main Python code
        async with session.post(MAIN_PYTHON_URL, json={
            "absolutePath": folder_path.absolutePath,
            "folderName": folder_path.folderName
        }) as response:
            if response.status != 200:
                error_text = await response.text()
                raise HTTPException(status_code=500, detail=f"Main Python code error: {error_text}")

            # The main Python code returns the file list
            file_list_data = await response.json()

    # Now store the received file list in the database
    return await store_file_list(file_list_data)

async def store_file_list(file_list_data: dict):
    folder_name = file_list_data["folderName"]
    files = file_list_data["files"]

    print(f"💾 Storing file list in DB for folder: {folder_name}")

    async with app.state.pool.acquire() as conn:
        # Insert folder and get its ID
        folder_id = await conn.fetchval(
            "INSERT INTO folders (name) VALUES ($1) RETURNING id",
            folder_name
        )
        
        # Insert all files in bulk
        if files:
            values = [(file, folder_id) for file in files]
            await conn.executemany(
                "INSERT INTO files (name, folder_id) VALUES ($1, $2)",
                values
            )
        
        return {
            "status": "ok", 
            "folder_id": folder_id, 
            "file_count": len(files)
        }

@app.get("/")
async def home():
    return {"message": "Manager is running ✅"}

# Add this to your app.py in the Manager service
@app.get("/get-folders")
async def get_folders():
    try:
        async with app.state.pool.acquire() as conn:
            # Get all folders with their files
            folders = await conn.fetch('''
                SELECT f.id, f.name, array_agg(fl.name) as files
                FROM folders f
                LEFT JOIN files fl ON f.id = fl.folder_id
                GROUP BY f.id, f.name
                ORDER BY f.id DESC
            ''')
            
            return [
                {
                    "id": folder["id"],
                    "name": folder["name"],
                    "files": folder["files"] or [],
                    "file_count": len(folder["files"] or [])
                }
                for folder in folders
            ]
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


@app.delete("/clear-db")
async def clear_database():
    try:
        async with app.state.pool.acquire() as conn:
            # Delete all files first (to maintain foreign key constraints)
            await conn.execute("DELETE FROM files")
            # Then delete all folders
            await conn.execute("DELETE FROM folders")
            
            return {"message": "Database cleared successfully", "deleted": True}
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

@app.get("/debug-db")
async def debug_db():
    try:
        async with app.state.pool.acquire() as conn:
            # Get all folders with their files
            folders = await conn.fetch('''
                SELECT f.id, f.name, array_agg(fl.name) as files
                FROM folders f
                LEFT JOIN files fl ON f.id = fl.folder_id
                GROUP BY f.id, f.name
                ORDER BY f.id
            ''')
            
            return [
                {
                    "id": folder["id"],
                    "name": folder["name"],
                    "files": folder["files"] or []
                }
                for folder in folders
            ]
            

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")