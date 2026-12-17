#!/data/data/com.termux/files/usr/bin/bash

clear

echo "======================================"
echo " X7SHAFIN WIFI SECURITY TOOLKIT"
echo " Installation Script - Version 2.0"
echo "======================================"

echo ""
echo "[1] Updating Termux packages..."

pkg update -y
pkg upgrade -y

echo ""
echo "[2] Installing Python..."

pkg install python -y

echo ""
echo "[3] Checking project files..."

if [ ! -f "x7shafin.py" ]; then
    echo "ERROR: x7shafin.py not found!"
    echo "Run this script from the project directory."
    exit 1
fi

echo ""
echo "[4] Creating reports directory..."

mkdir -p reports

echo ""
echo "[5] Checking Python files..."

python -m compileall -q .

if [ $? -ne 0 ]; then
    echo "Python file check failed!"
    exit 1
fi

echo ""
echo "======================================"
echo " Installation completed successfully!"
echo "======================================"

echo ""
echo "To start the toolkit, run:"
echo "python x7shafin.py"
