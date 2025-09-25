#!/bin/bash

echo "🛑 Stopping Folder Manager System..."
echo "======================================"

docker-compose down

echo "✅ All services stopped"
echo "💾 Database volume preserved (data is safe)"