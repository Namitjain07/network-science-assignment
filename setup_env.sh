#!/bin/bash

# Network Science Assignment - Environment Setup Script
# This script creates and configures the conda environment

echo "================================================"
echo "Network Science Assignment - Environment Setup"
echo "================================================"
echo ""

# Check if conda is installed
if ! command -v conda &> /dev/null
then
    echo "❌ Error: Conda is not installed or not in PATH"
    echo "Please install Miniconda or Anaconda first:"
    echo "https://docs.conda.io/en/latest/miniconda.html"
    exit 1
fi

echo "✓ Conda found: $(conda --version)"
echo ""

# Remove existing environment if it exists
ENV_NAME="network-science-assignment"
if conda env list | grep -q "^${ENV_NAME} "; then
    echo "⚠️  Environment '${ENV_NAME}' already exists"
    read -p "Do you want to remove it and create a fresh one? (y/n) " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "Removing existing environment..."
        conda env remove -n ${ENV_NAME} -y
        echo "✓ Removed"
    else
        echo "Keeping existing environment. Exiting..."
        exit 0
    fi
fi

echo ""
echo "Creating conda environment from environment.yml..."
echo "This may take a few minutes..."
echo ""

# Create environment from YAML file
conda env create -f environment.yml

if [ $? -eq 0 ]; then
    echo ""
    echo "================================================"
    echo "✓ Environment created successfully!"
    echo "================================================"
    echo ""
    echo "To activate the environment, run:"
    echo "    conda activate ${ENV_NAME}"
    echo ""
    echo "To start Jupyter Notebook, run:"
    echo "    jupyter notebook Assignment1_Network_Analysis.ipynb"
    echo ""
    echo "To deactivate when done, run:"
    echo "    conda deactivate"
    echo ""
    echo "To export to PDF, run:"
    echo "    jupyter nbconvert --to pdf Assignment1_Network_Analysis.ipynb"
    echo ""
else
    echo ""
    echo "❌ Error: Failed to create environment"
    echo "Please check the error messages above"
    exit 1
fi
