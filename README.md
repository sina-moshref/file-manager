📁 Folder Manager System
A complete full-stack application for scanning, storing, and managing folder structures with a modern web interface. Users can select folders, scan their contents, and view the file hierarchy through an intuitive React frontend.

🚀 Features
🌐 Web-Based Interface - Modern React frontend for folder selection

📊 File Structure Storage - PostgreSQL database for persistent storage

🔍 File System Integration - Direct filesystem access via Docker volumes

🎯 Cross-Platform Support - Windows path handling with drive mapping

⚡ Real-Time Display - Instant folder structure visualization

🗑️ Data Management - One-click database clearing

🐳 Containerized Deployment - Full Docker Compose setup

🔄 Automation Scripts - Bash scripts for easy management

🏗️ System Architecture
text
Frontend (React) → Backend (Node.js/Express) → Manager (FastAPI) → Database (PostgreSQL)
↓
File System (via Docker Volumes)
📦 Tech Stack
Component Technology
Frontend React.js + Vite
Backend Node.js + Express
API Gateway FastAPI (Python)
Database PostgreSQL
Containerization Docker + Docker Compose
File Processing Python + AsyncPG
🛠️ Quick Start
Prerequisites
Docker Desktop

Docker Compose

Git

Installation & Running
Clone the repository

bash
git clone <your-repository-url>
cd folder-manager
Start with automation scripts (Recommended)

bash

# Make scripts executable (Linux/Mac)

chmod +x start.sh stop.sh restart.sh

# Start the system

./start.sh
Or use Docker Compose directly

bash

# Start all services

docker-compose up -d

# View logs

docker-compose logs -f
Access the application

Frontend: http://localhost:5173

Backend API: http://localhost:5000

Manager API: http://localhost:8000

Database: localhost:5432

🎮 Usage

1. Upload a Folder
   Open http://localhost:5173 in your browser

Click "Select Folder" and choose any directory

Enter the absolute path when prompted (e.g., E:/Projects/MyProject)

Click "Process Folder" to scan and store the structure

2. View Stored Data
   The dashboard displays all scanned folders

Each folder card shows:

Folder name

Number of files

File hierarchy structure

Quick file preview

3. Manage Data
   Refresh: Click the refresh button to update the view

Clear Database: Use the "Clear Database" button (with confirmation)

Auto-refresh: Interface updates automatically after operations

🔧 API Endpoints
Manager Service (FastAPI - Port 8000)
Method Endpoint Description
POST /receive-folder-path Process folder path and scan files
GET /get-folders Retrieve all stored folders and files
DELETE /clear-db Clear database contents
GET /debug-db Debug endpoint for raw data
GET /debug-fs Check filesystem access
Backend Service (Node.js - Port 5000)
Method Endpoint Description
POST /api/folder Receive folder data from frontend
GET /api/folders Get all stored folders
DELETE /api/clear-db Clear database
📁 Project Structure
text
folder-manager/
├── docker-compose.yml # Multi-service configuration
├── start.sh # Startup automation script
├── stop.sh # Shutdown script
├── restart.sh # Restart script
├── .gitignore # Git ignore rules
└── README.md # This file

Services (Docker Images):
├── Frontend: sinamoshref/newfolder2-frontend
├── Backend: sinamoshref/newfolder2-backend  
├── Manager: sinamoshref/newfolder2-manager
└── Database: postgres:15
⚙️ Configuration
Environment Variables
bash

# Database

DATABASE_URL=postgresql://user_test:password_test@db:5432/mydb

# Service Ports

FRONTEND_PORT=5173
BACKEND_PORT=5000
MANAGER_PORT=8000
DATABASE_PORT=5432
Volume Mounts
The system uses Docker volumes for:

Database persistence: postgres_data volume

Filesystem access: Windows drives (C:/, D:/, E:/) mounted as read-only

Application data: Managed internally by containers

🐳 Docker Management
Automation Scripts
bash

# Start all services (with health checks)

./start.sh

# Stop all services (preserves database)

./stop.sh

# Restart the entire system

./restart.sh

# View specific service logs

docker-compose logs -f manager
docker-compose logs -f backend
Manual Docker Commands
bash

# Check service status

docker-compose ps

# View all logs

docker-compose logs -f

# Restart specific service

docker-compose restart manager

# Stop and remove everything (including volumes)

docker-compose down -v

# Build specific service

docker-compose build manager
🔍 Troubleshooting
Common Issues
Database Connection Issues

bash

# Check if database is running

docker-compose logs db

# Test database connection

docker exec db pg_isready -U user_test -d mydb
File Scanning Problems

bash

# Check filesystem access

curl http://localhost:8000/debug-fs

# Verify volume mounts

docker exec manager ls -la /host-fs/
Port Conflicts

bash

# Check what's using ports

netstat -ano | findstr :5000 # Windows
lsof -i :5000 # Linux/Mac
Debug Endpoints
Service Health: http://localhost:8000/

Database Debug: http://localhost:8000/debug-db

Filesystem Debug: http://localhost:8000/debug-fs

🚀 Deployment
Production Deployment
bash

# Use production compose file (if available)

docker-compose -f docker-compose.prod.yml up -d

# Set production environment variables

export NODE_ENV=production
export DATABASE_URL=your_production_db_url
Development Mode
bash

# Enable development features

docker-compose -f docker-compose.dev.yml up -d
🤝 Contributing
Fork the repository

Create a feature branch (git checkout -b feature/amazing-feature)

Commit changes (git commit -m 'Add amazing feature')

Push to branch (git push origin feature/amazing-feature)

Open a Pull Request

📝 License
This project is licensed under the MIT License - see the LICENSE file for details.

🙏 Acknowledgments
Docker community for containerization tools

FastAPI for excellent Python web framework

React team for frontend framework

PostgreSQL for reliable database system

🆘 Support
If you encounter issues:

Check the troubleshooting section above

Examine container logs: docker-compose logs

Verify Docker is running: docker info

Check service health: docker-compose ps

Need help? Check the logs and debug endpoints first! Most issues can be resolved by examining the service logs.

Happy folder managing! 🎉
