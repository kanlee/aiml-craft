#!/bin/bash

# Start backend server in background
echo "Starting backend server..."
cd backend
python main.py &
BACKEND_PID=$!

# Wait for backend to start
sleep 5

# Check if backend is running
if curl -s http://localhost:8000/health > /dev/null; then
    echo "✅ Backend is running"
else
    echo "❌ Backend failed to start"
    kill $BACKEND_PID 2>/dev/null
    exit 1
fi

# Return to root directory
cd ..

# Create sample problems
echo "Creating sample problems..."
python create_sample_problems.py

# Start frontend
echo "Starting frontend..."
cd frontend
streamlit run app.py &
FRONTEND_PID=$!

echo ""
echo "🚀 Application is running!"
echo "Frontend: http://localhost:8501"
echo "Backend API: http://localhost:8000"
echo ""
echo "Press Ctrl+C to stop both servers"

# Wait for user interrupt
trap 'echo "Stopping servers..."; kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit 0' INT
wait