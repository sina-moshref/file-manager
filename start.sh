#!/bin/bash

# =============================================
# Docker Compose Startup Script
# =============================================

echo "🚀 Starting Folder Manager System..."
echo "======================================"

# Function to check if Docker is running
check_docker() {
    if ! docker info > /dev/null 2>&1; then
        echo "❌ Docker is not running. Please start Docker Desktop first."
        exit 1
    fi
    echo "✅ Docker is running"
}

# Function to check if ports are available
check_ports() {
    local ports=("5000" "5173" "8000" "5432")
    for port in "${ports[@]}"; do
        if nc -z localhost $port 2>/dev/null; then
            echo "❌ Port $port is already in use. Please free the port and try again."
            exit 1
        fi
    done
    echo "✅ All ports are available"
}

# Function to build and start services
start_services() {
    echo "📦 Building and starting Docker services..."
    echo "------------------------------------------"
    
    # Build and start all services
    docker-compose down  # Clean up any previous instances
    docker-compose up --build -d
    
    # Wait for services to initialize
    echo "⏳ Waiting for services to start..."
    sleep 10
    
    # Check if services are healthy
    check_services
}

# Function to check service status
check_services() {
    echo "🔍 Checking service status..."
    echo "------------------------------------------"
    
    services=("db" "manager" "backend" "frontend")
    
    for service in "${services[@]}"; do
        if docker-compose ps | grep -q "$service.*Up"; then
            echo "✅ $service is running"
        else
            echo "❌ $service failed to start"
            docker-compose logs "$service"
        fi
    done
}

# Function to display service URLs
show_urls() {
    echo "🌐 Service URLs:"
    echo "------------------------------------------"
    echo "📊 Frontend:    http://localhost:5173"
    echo "🔧 Backend API: http://localhost:5000"
    echo "⚙️  Manager API: http://localhost:8000"
    echo "🐘 Database:    localhost:5432"
    echo ""
    echo "💡 Open your browser to: http://localhost:5173"
    echo "======================================"
}

# Function to follow logs
follow_logs() {
    read -p "📋 Do you want to view logs? (y/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "📜 Following logs (Press Ctrl+C to stop viewing logs, services will continue running)..."
        docker-compose logs -f
    fi
}

# Main execution
main() {
    echo "🔍 Performing pre-flight checks..."
    check_docker
    check_ports
    
    echo ""
    start_services
    echo ""
    show_urls
    echo ""
    follow_logs
}

# Run the main function
main