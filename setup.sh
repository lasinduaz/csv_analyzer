#!/bin/bash
# Setup script for CSV Analyzer
# Run with: bash setup.sh

echo "======================================"
echo "  CSV Analyzer Setup"
echo "======================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed!"
    echo "Please install Python 3.8 or higher from https://www.python.org/"
    exit 1
fi

echo "✓ Python found: $(python3 --version)"
echo ""

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip is not installed!"
    echo "Please install pip"
    exit 1
fi

echo "✓ pip found: $(pip3 --version)"
echo ""

# Create virtual environment (optional but recommended)
read -p "Create virtual environment? (recommended) [y/n]: " create_venv

if [ "$create_venv" = "y" ] || [ "$create_venv" = "Y" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    
    echo "Activating virtual environment..."
    source venv/bin/activate
    
    echo "✓ Virtual environment created and activated"
    echo ""
fi

# Install dependencies
echo "Installing dependencies..."
pip3 install -r requirement.txt

if [ $? -eq 0 ]; then
    echo "✓ Dependencies installed successfully!"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo ""

# Create necessary directories
echo "Creating output directories..."
mkdir -p logs
mkdir -p exports
mkdir -p visualizations

echo "✓ Directories created"
echo ""

# Run tests
read -p "Run tests? [y/n]: " run_tests

if [ "$run_tests" = "y" ] || [ "$run_tests" = "Y" ]; then
    echo "Running tests..."
    pytest test_analyzer.py -v
    echo ""
fi

echo "======================================"
echo "  Setup Complete!"
echo "======================================"
echo ""
echo "To get started:"
echo ""
echo "  1. Interactive mode:"
echo "     python3 menu.py"
echo ""
echo "  2. Simple mode:"
echo "     python3 main.py"
echo ""
echo "  3. Quick start guide:"
echo "     See QUICKSTART.md"
echo ""
echo "  4. Full documentation:"
echo "     See README.md"
echo ""

if [ "$create_venv" = "y" ] || [ "$create_venv" = "Y" ]; then
    echo "Note: To activate virtual environment next time, run:"
    echo "      source venv/bin/activate"
    echo ""
fi

echo "Happy analyzing! 📊"
echo ""
