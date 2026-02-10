# Network Science - Assignment 1

## Overview
This repository contains a comprehensive implementation of network analysis algorithms from scratch, without using NetworkX or igraph libraries.

## Contents
- `Assignment1_Network_Analysis.ipynb` - Main Jupyter Notebook with all implementations
- `README.md` - This file

## Assignment Tasks Completed

### Task 1: Basic Network Analysis (N > 200)
- ✅ Adjacency matrix and edge list representation
- ✅ Network visualization
- ✅ Sparseness analysis
- ✅ Average degree computation
- ✅ Scaled degree distribution (pk × k)
- ✅ Average path length (using BFS)
- ✅ Diameter computation
- ✅ Average clustering coefficient

### Task 2: Directed Graph Analysis
- ✅ In-degree and out-degree computation
- ✅ Degree distribution plots for directed networks

### Task 3: Weighted Network Analysis
- ✅ Weighted degree (strength) definition and implementation
- ✅ Weighted clustering coefficient
- ✅ Weighted degree distribution plot
- ✅ Clustering coefficient vs degree plot

### Task 4: Gilbert Random Graph
- ✅ Gilbert random graph generation
- ✅ Degree distribution comparison (real vs random)
- ✅ Statistics over 100 instances

### Task 5: BFS from Scratch
- ✅ Complete BFS implementation
- ✅ Distance computation
- ✅ Parent tree construction
- ✅ Layer-by-layer node grouping
- ✅ Demonstration on test graph
- ✅ BFS tree visualization

## Requirements
Only standard libraries and numpy (for arrays only) are used:
- Python 3.x
- matplotlib (for visualization)
- numpy (optional, only for arrays)
- Standard libraries: random, math, collections

## Installation
```bash
# Install required packages
pip install matplotlib numpy jupyter
```

## Usage
1. Open the Jupyter Notebook:
```bash
jupyter notebook Assignment1_Network_Analysis.ipynb
```

2. Run all cells sequentially to see the complete analysis

3. The notebook generates:
   - Network visualizations
   - Degree distributions
   - BFS tree visualizations
   - Statistical analysis
   - Comparison plots

## Implementation Details

### Key Features
- **No NetworkX/igraph**: All algorithms implemented from scratch
- **Well-documented**: Detailed comments and markdown explanations
- **Comprehensive**: Covers all assignment requirements
- **Visualizations**: Clear plots for all analyses
- **Sample data**: Generates sample networks for demonstration

### Algorithms Implemented
1. **Adjacency representations**: Matrix and list
2. **BFS**: Complete implementation with distances, parents, layers
3. **Degree calculations**: Regular, in/out, weighted
4. **Clustering coefficient**: Regular and weighted versions
5. **Path analysis**: Shortest paths, diameter
6. **Random graph**: Gilbert model G(n,p)

### Data Structures
- Adjacency matrices (2D lists)
- Adjacency lists (defaultdict)
- Edge lists (tuples)
- Dictionaries for efficient lookup

## Network Characteristics Analyzed
- **Size**: Number of nodes and edges
- **Sparseness**: Ratio of missing to possible edges
- **Degree**: Average, distribution, in/out, weighted
- **Distance**: Average path length, diameter
- **Clustering**: Local and global clustering coefficients
- **Comparison**: Real network vs random graph

## Output
The notebook produces:
- Statistical summaries
- Visualization plots
- Degree distributions
- Network metrics
- BFS tree diagrams

## Notes
- Network generation uses random sampling for demonstration
- You can replace the sample data with real-world network datasets
- All visualizations are created using matplotlib
- The code is optimized for clarity, not just performance

## Author
[Your Name]

## Date
February 11, 2026

## License
Educational use only
