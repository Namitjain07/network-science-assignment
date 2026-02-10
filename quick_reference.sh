#!/bin/bash

# Quick Reference for Network Science Assignment

cat << 'EOF'

╔════════════════════════════════════════════════════════════╗
║     Network Science Assignment - Quick Reference          ║
╔════════════════════════════════════════════════════════════╝

📦 SETUP ENVIRONMENT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  ./setup_env.sh                    # Automated setup
  conda env create -f environment.yml    # Manual setup

🚀 START WORKING
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  conda activate network-science-assignment
  jupyter notebook Assignment1_Network_Analysis.ipynb

📄 EXPORT TO PDF
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  jupyter nbconvert --to pdf Assignment1_Network_Analysis.ipynb

🧪 TEST INSTALLATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  python network_analysis_utils.py
  python -c "import numpy, matplotlib; print('✓ Working!')"

🛑 STOP WORKING
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  conda deactivate

📋 FILES IN PROJECT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  ├── Assignment1_Network_Analysis.ipynb   # Main notebook
  ├── environment.yml                      # Conda config
  ├── setup_env.sh                         # Setup script
  ├── network_analysis_utils.py            # Helper functions
  ├── README.md                            # Documentation
  ├── CONDA_SETUP.md                       # Setup guide
  ├── SUBMISSION_GUIDE.md                  # Submission help
  ├── requirements.txt                     # Pip requirements
  └── sample_network.txt                   # Sample data

📚 DOCUMENTATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  README.md           → Project overview
  CONDA_SETUP.md      → Detailed conda setup guide
  SUBMISSION_GUIDE.md → How to submit assignment

🔧 TROUBLESHOOTING
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Conda not found?     → Install Miniconda
  PDF fails?           → Use browser print-to-PDF
  Kernel not found?    → Restart Jupyter
  See CONDA_SETUP.md for detailed solutions

EOF
