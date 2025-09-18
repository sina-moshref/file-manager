:

📁 Folder Manager System
A full-stack application that allows users to select folders, scan their contents, and store the file structure in a database with a beautiful web interface.

🚀 Features
🌐 Web-based Folder Selection - Browser interface for selecting folders

📊 File Structure Storage - Stores folder hierarchy in PostgreSQL database

🎯 Absolute Path Processing - Local Python processor for filesystem access

⚡ Real-time Display - Instant visualization of stored folder structures

🗑️ One-Click Cleanup - Easy database clearing functionality

🐳 Dockerized - Full containerization for easy deployment

🏗️ System Architecture
text
Frontend (React) → Backend (Node.js) → Manager (FastAPI) → Main Processor (Python) → Database (PostgreSQL)
📦 Tech Stack
Frontend: React.js + Vite

Backend: Node.js + Express

API Gateway: FastAPI (Python)

Database: PostgreSQL

Containerization: Docker + Docker Compose

File Processing: Python + AsyncPG

🛠️ Installation & Setup
Prerequisites
Docker Desktop

Docker Compose

Python 3.11+ (for local processor)

Quick Start
Clone the repository

bash
git clone <your-repo-url>
cd folder-manager
Start the application

bash
docker-compose up --build
Access the services

Start the Local Python Processor (on your host machine - NEW TERMINAL):

bash

# Install requirements (one-time)

pip install fastapi uvicorn aiohttp

# Run the main processor

python manager/main_processor.py

Frontend: http://localhost:5173

Backend API: http://localhost:5000

Manager API: http://localhost:8000

Main Processor: http://localhost:8002

Database: localhost:5432 (mydb)

Manual Setup (Development)
Start the database

bash
docker-compose up db -d
Start the local Python processor

bash
cd manager
pip install -r requirements.txt
python main_processor.py
Start the backend services

bash
docker-compose up backend manager frontend
🎮 Usage

1. Upload a Folder
   Click "Select Folder" in the web interface

Select any folder from your system

Enter the absolute path when prompted

Click "Process Folder" to scan and store

2. View Stored Data
   The main dashboard displays all stored folders

Each folder card shows:

Folder name

Number of files

First 5 files with "show more" option

3. Manage Database
   Refresh: Click the refresh button to update the view

Clear All: Use the "Clear Database" button to remove all data

⚠️ Confirmation dialog prevents accidental deletion

🔧 API Endpoints
Manager Service (FastAPI)
POST /receive-folder-path - Process folder path

GET /get-folders - Retrieve all folders and files

DELETE /clear-db - Clear database contents

GET /debug-db - Debug endpoint for raw data

Backend Service (Node.js)
POST /api/folder - Receive folder data from frontend

GET /api/folders - Get all stored folders

DELETE /api/clear-db - Clear database

🐛 Troubleshooting
Common Issues
Database Connection Refused

bash
docker-compose down -v
docker-compose up --build
Port Already in Use

bash

# Check running containers

docker ps

# Stop conflicting containers

docker stop <container-name>
Permission Denied (Windows)

Use Git Bash instead of Command Prompt

Or update Dockerfile to handle permissions internally

Debug Commands
bash

# Check container logs

docker-compose logs manager
docker-compose logs db

# Test database connection

docker exec -it db psql -U user_test -d mydb

# Check network connectivity

docker exec manager ping db
📁 Project Structure
text
project/
├── medical/
│ ├── frontend/ # React application
│ └── backend/ # Node.js Express server
├── manager/
│ ├── app.py # FastAPI manager service
│ ├── requirements.txt # Python dependencies
│ └── Dockerfile # Manager container setup
├── docker-compose.yml # Multi-container setup
└── README.md # This file
🚀 Deployment
Production Build
bash
docker-compose -f docker-compose.prod.yml up --build
Environment Variables
bash

# Database configuration

DATABASE_URL=postgresql://user:password@host:port/dbname

# Service ports

FRONTEND_PORT=5173
BACKEND_PORT=5000
MANAGER_PORT=8000
🤝 Contributing
Fork the repository

Create a feature branch (git checkout -b feature/amazing-feature)

Commit changes (git commit -m 'Add amazing feature')

Push to branch (git push origin feature/amazing-feature)

Open a Pull Request

📝 License
This project is licensed under the MIT License - see the LICENSE.md file for details.

🙏 Acknowledgments
Docker community for containerization tools

FastAPI for excellent Python web framework

React team for frontend framework

PostgreSQL for reliable database system

🆘 Support
If you encounter any problems:

Check the troubleshooting section above

Examine container logs: docker-compose logs

Ensure all ports are available

Verify Docker is running correctly

Happy coding! 🎉
