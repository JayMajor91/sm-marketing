#!/bin/bash

# Cortez AI Kanban Board Startup Script

KANBAN_DIR="/home/clawd/.openclaw/workspace/kanban"
PORT=8080

echo "🔥 Starting Cortez AI Kanban Board..."

# Kill any existing server on the port
pkill -f "python3 -m http.server $PORT"

# Wait a moment
sleep 1

# Start the server
cd "$KANBAN_DIR"
EXTERNAL_IP=$(curl -s -4 ifconfig.me)
echo "📂 Serving from: $KANBAN_DIR"
echo "🌐 Local URL: http://localhost:$PORT"
echo "🌍 External URL: http://$EXTERNAL_IP:$PORT"
echo "🔗 Access your board at: http://$EXTERNAL_IP:$PORT"
echo ""
echo "Press Ctrl+C to stop the server"
echo "=========================="

python3 -m http.server $PORT --bind 0.0.0.0