#!/bin/bash

echo "==============================================="
echo "ICT Lab Usage Report Generator"
echo "==============================================="
echo ""
echo "Checking Python installation..."
python3 --version
echo ""
echo "Installing dependencies..."
pip3 install -r requirements.txt
echo ""
echo "Generating reports..."
python3 generate_report.py
echo ""
echo "==============================================="
echo "Report generation complete!"
echo "Check the 'output' folder for your reports."
echo "==============================================="
