# Conda Environment Setup Guide

## Quick Start

### Option 1: Automated Setup (Recommended)
```bash
# Make script executable
chmod +x setup_env.sh

# Run the setup script
./setup_env.sh
```

### Option 2: Manual Setup
```bash
# Create environment from YAML file
conda env create -f environment.yml

# Activate the environment
conda activate network-science-assignment
```

## Environment Details

**Environment Name:** `network-science-assignment`

**Python Version:** 3.10

**Key Packages:**
- `jupyter` - Jupyter Notebook interface
- `jupyterlab` - JupyterLab interface (alternative)
- `numpy` - Numerical computing (for arrays only)
- `matplotlib` - Plotting and visualization
- `seaborn` - Statistical visualization
- `pandas` - Data manipulation (optional)
- `nbconvert` - Notebook conversion (for PDF export)
- `pandoc` - Document converter

## Usage

### Activate Environment
```bash
conda activate network-science-assignment
```

### Start Jupyter Notebook
```bash
# Classic Notebook interface
jupyter notebook Assignment1_Network_Analysis.ipynb

# Or JupyterLab interface
jupyter lab Assignment1_Network_Analysis.ipynb
```

### Export to PDF

#### Method 1: nbconvert (Simple HTML to PDF)
```bash
# Ensure environment is activated
conda activate network-science-assignment

# Convert to PDF via HTML
jupyter nbconvert --to pdf Assignment1_Network_Analysis.ipynb
```

#### Method 2: LaTeX (Higher Quality)
```bash
# Install LaTeX (if not already installed)
# Ubuntu/Debian:
sudo apt-get install texlive-xetex texlive-fonts-recommended texlive-plain-generic

# macOS:
brew install basictex

# Then convert
jupyter nbconvert --to pdf Assignment1_Network_Analysis.ipynb
```

#### Method 3: Print from Browser
```bash
# Start notebook
jupyter notebook Assignment1_Network_Analysis.ipynb

# In browser:
# 1. Run all cells (Cell -> Run All)
# 2. File -> Print Preview
# 3. Print to PDF
```

### Deactivate Environment
```bash
conda deactivate
```

## Managing the Environment

### Update Environment
```bash
# Update all packages
conda activate network-science-assignment
conda update --all
```

### Add New Package
```bash
conda activate network-science-assignment
conda install package_name
```

### Export Environment (for sharing)
```bash
conda activate network-science-assignment
conda env export > environment_frozen.yml
```

### Remove Environment
```bash
conda env remove -n network-science-assignment
```

## Verification

### Check Installation
```bash
# Activate environment
conda activate network-science-assignment

# List all packages
conda list

# Check Python version
python --version

# Check Jupyter
jupyter --version

# Test imports
python -c "import numpy, matplotlib, jupyter; print('✓ All packages working!')"
```

### Run Quick Test
```bash
conda activate network-science-assignment
python network_analysis_utils.py
```

## Troubleshooting

### Issue: Conda command not found
**Solution:**
```bash
# Add conda to PATH (adjust path to your installation)
export PATH="$HOME/miniconda3/bin:$PATH"

# Or for Anaconda
export PATH="$HOME/anaconda3/bin:$PATH"

# Make permanent by adding to ~/.bashrc or ~/.zshrc
```

### Issue: Environment creation fails
**Solution:**
```bash
# Update conda first
conda update -n base -c defaults conda

# Try creating environment again
conda env create -f environment.yml
```

### Issue: PDF conversion fails
**Solution:**
```bash
# Install required LaTeX packages
conda activate network-science-assignment
conda install -c conda-forge pandoc texlive-core

# Or use HTML method instead
jupyter nbconvert --to html Assignment1_Network_Analysis.ipynb
# Then print HTML to PDF from browser
```

### Issue: Jupyter kernel not found
**Solution:**
```bash
conda activate network-science-assignment
python -m ipykernel install --user --name network-science-assignment --display-name "Python (Network Science)"
```

### Issue: Permission denied on setup_env.sh
**Solution:**
```bash
chmod +x setup_env.sh
```

## Additional Configuration

### Configure Jupyter for Better Output
```bash
conda activate network-science-assignment

# Create Jupyter config
jupyter notebook --generate-config

# Edit config file (optional)
# Location: ~/.jupyter/jupyter_notebook_config.py
```

### Enable Jupyter Extensions (Optional)
```bash
conda activate network-science-assignment
conda install -c conda-forge jupyter_contrib_nbextensions
jupyter contrib nbextension install --user
```

## System Requirements

- **OS:** Linux, macOS, or Windows
- **Disk Space:** ~500 MB for environment
- **RAM:** 2 GB minimum, 4 GB recommended
- **Conda/Miniconda:** Latest version

## Getting Conda

If you don't have Conda installed:

### Linux/macOS:
```bash
# Download Miniconda installer
wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh

# Run installer
bash Miniconda3-latest-Linux-x86_64.sh

# Follow prompts and restart terminal
```

### Windows:
Download and run the installer from:
https://docs.conda.io/en/latest/miniconda.html

## Environment File Details

The `environment.yml` file specifies:
- Python version and core packages from conda-forge
- Jupyter ecosystem (notebook, lab, nbconvert)
- Scientific computing (numpy)
- Visualization (matplotlib, seaborn)
- PDF export tools (pandoc, nbconvert)

All packages are pinned to specific major versions for reproducibility.

## Best Practices

1. **Always activate** the environment before working
2. **Keep environment isolated** - don't modify base conda environment
3. **Export environment** before sharing project
4. **Document changes** if you add packages
5. **Use conda first**, pip as fallback

## Support

For conda-specific issues:
- Conda docs: https://docs.conda.io/
- Conda cheatsheet: https://docs.conda.io/projects/conda/en/latest/user-guide/cheatsheet.html

For assignment-specific issues:
- Check README.md
- Review SUBMISSION_GUIDE.md

---

**Happy coding!** 🚀
