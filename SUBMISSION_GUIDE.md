# Assignment 1 Submission Guide

## Files to Submit

1. **Jupyter Notebook**: `Assignment1_Network_Analysis.ipynb`
2. **PDF of Notebook**: `Assignment1_Network_Analysis.pdf`
3. **Data files**: `sample_network.txt` (if using custom data)
4. **Helper module**: `network_analysis_utils.py` (optional, contains all functions)

## How to Generate PDF from Jupyter Notebook

### Method 1: Using Jupyter Notebook Interface
1. Open the notebook in Jupyter
2. Go to `File` → `Download as` → `PDF via LaTeX` or `PDF via HTML`
3. Save the PDF file

### Method 2: Using nbconvert (Command Line)
```bash
# Install nbconvert if not already installed
pip install nbconvert

# Convert to PDF via HTML (recommended)
jupyter nbconvert --to pdf Assignment1_Network_Analysis.ipynb

# Or convert to HTML first, then print to PDF
jupyter nbconvert --to html Assignment1_Network_Analysis.ipynb
# Then open the HTML file in browser and print to PDF
```

### Method 3: Using nbconvert with LaTeX
```bash
# Requires LaTeX installation
# Install LaTeX first:
# Ubuntu/Debian: sudo apt-get install texlive-xetex texlive-fonts-recommended texlive-plain-generic
# macOS: brew install basictex
# Windows: Install MiKTeX or TeX Live

jupyter nbconvert --to pdf Assignment1_Network_Analysis.ipynb
```

### Method 4: Print from Browser
1. Run the notebook: `jupyter notebook Assignment1_Network_Analysis.ipynb`
2. Execute all cells: `Cell` → `Run All`
3. Open print dialog: `File` → `Print Preview`
4. Print to PDF using your browser's print function

## Running the Notebook

### Step 1: Install Dependencies
```bash
pip install jupyter matplotlib numpy
```

### Step 2: Start Jupyter
```bash
cd /home/namitjain07/Desktop/NS
jupyter notebook
```

### Step 3: Open and Run
1. Click on `Assignment1_Network_Analysis.ipynb`
2. Run all cells: `Kernel` → `Restart & Run All`
3. Wait for all computations to complete
4. Review all outputs and visualizations

### Step 4: Generate PDF
Follow one of the methods above to create the PDF

## Submission Checklist

- [ ] Jupyter Notebook (.ipynb file)
- [ ] PDF of executed notebook (with all outputs visible)
- [ ] Data files (if using external data)
- [ ] README.md (documentation)
- [ ] Short report (≤4 pages) with methods, results, and observations

## Report Structure (≤4 pages)

### Page 1: Introduction and Methods
- Brief description of each task
- Methods used for each algorithm
- Network characteristics

### Page 2: Task 1 & 2 Results
- Network analysis results (adjacency, sparseness, degree)
- Path length, diameter, clustering coefficient
- Directed graph analysis

### Page 3: Task 3 & 4 Results
- Weighted network analysis
- Gilbert random graph comparison
- Key observations

### Page 4: Task 5 Results and Conclusions
- BFS implementation results
- Overall observations
- Key findings and insights

## Key Observations to Include

1. **Network Sparseness**: Comment on how sparse the network is
2. **Degree Distribution**: Shape and characteristics
3. **Small-World Properties**: Compare path length and clustering
4. **Random vs Real**: How does the real network differ from random?
5. **BFS Efficiency**: Time complexity and practical performance

## Grading Breakdown (Reference)

- Task 1: 12 points (all sub-tasks)
- Task 2: 3 points
- Task 3: 5 points
- Task 4: 5 points
- Task 5: 5 points
- **Total: 30 points**

## Tips for a Great Submission

1. **Documentation**: Add comments explaining your logic
2. **Visualizations**: Ensure all plots are clear and labeled
3. **Analysis**: Don't just compute—interpret the results
4. **Comparison**: Compare different metrics and methods
5. **Validation**: Verify results make sense
6. **Formatting**: Keep code clean and well-organized
7. **Reproducibility**: Ensure anyone can run your notebook

## Common Issues and Solutions

### Issue 1: LaTeX not installed for PDF conversion
**Solution**: Use HTML method or browser print-to-PDF

### Issue 2: Plots not showing in PDF
**Solution**: Ensure all cells are executed before conversion

### Issue 3: Large file size
**Solution**: Reduce network size for visualization samples

### Issue 4: Memory issues with large networks
**Solution**: Use sampling for visualization, full network for computation

## Verification

Before submitting, verify:
1. ✅ All cells execute without errors
2. ✅ All visualizations are displayed
3. ✅ No NetworkX or igraph imports
4. ✅ All tasks are completed
5. ✅ PDF is readable and complete
6. ✅ Code is well-documented
7. ✅ Results are discussed

## Contact
If you have questions about the assignment or submission, contact your instructor or TA.

---
**Good luck with your submission!**
