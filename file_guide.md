# Project Files Overview

## Core Files

### 1. `README.md`
**Purpose:** Complete project documentation  
**Contains:**
- Executive summary of results
- Algorithm explanations
- Usage instructions
- Customization guide
- Technical implementation details

**Read this first** for understanding the project.

---

### 2. `tsp_mutation_benchmark.py`
**Purpose:** Main benchmark script  
**Functions:**
- Loads US cities and world capitals datasets
- Runs genetic algorithm with swap/inversion mutations
- Generates convergence plots
- Outputs statistical comparison

**Usage:**
```bash
python3 tsp_mutation_benchmark.py
```

**Output:**
- Console: Convergence statistics, comparison tables
- File: `mutation_comparison.png` (convergence plots)

**Runtime:** ~11 seconds (3 runs × 2 datasets)

---

### 3. `run_benchmark.py`
**Purpose:** Quick-run wrapper with pre-flight checks  
**Features:**
- Validates dependencies installed
- Checks datasets exist
- Runs benchmark
- Verifies output generated

**Usage:**
```bash
python3 run_benchmark.py
```

**When to use:** First-time execution or troubleshooting

---

### 4. `detailed_analysis.py`
**Purpose:** Statistical deep-dive into mutation behavior  
**Analyzes:**
- Structural disruption (Hamming distance)
- Convergence stability (coefficient of variation)
- Best/worst performance across runs

**Usage:**
```bash
python3 detailed_analysis.py
```

**Output:**
```
STRUCTURAL DISRUPTION (Hamming Distance on 20-city tour)
────────────────────────────────────────────────────────────
Swap Mutation:       2.0 ± 0.0 positions changed
Inversion Mutation:  5.1 ± 2.8 positions changed

CONVERGENCE STABILITY (10 independent runs)
────────────────────────────────────────────────────────────
Swap Mutation:
  Mean distance:     24,567 km
  Coefficient of variation: 0.042
```

---

### 5. `usage_examples.py`
**Purpose:** Standalone code examples for custom implementations  
**Examples:**
1. Calculate distance between two cities
2. Create custom city tour
3. Run custom GA with custom parameters
4. Compare mutation effects on sample tour
5. Load and process custom datasets

**Usage:**
```bash
python3 usage_examples.py
```

**When to use:** Learning how to integrate functions into your own code

---

## Quick Reference

### Run Everything
```bash
# Full benchmark
python3 tsp_mutation_benchmark.py

# Statistical analysis
python3 detailed_analysis.py

# Code examples
python3 usage_examples.py
```

### Modify Parameters

**Change number of cities:**
```python
# In tsp_mutation_benchmark.py, line 172
sample_size=100  # Default: 50
```

**Change GA settings:**
```python
# In run_ga(), line 75
pop_size=200        # Population size
generations=300     # Iterations
mutation_rate=0.3   # Mutation probability
```

**Change number of benchmark runs:**
```python
# In benchmark_mutations(), line 172
n_runs=5  # Default: 3
```

---

## File Dependencies

```
README.md                    (standalone documentation)
├── tsp_mutation_benchmark.py (main script, no dependencies)
├── run_benchmark.py          → calls tsp_mutation_benchmark.py
├── detailed_analysis.py      → imports from tsp_mutation_benchmark.py
└── usage_examples.py         → imports from tsp_mutation_benchmark.py
```

**Required Python packages:**
- numpy
- pandas  
- matplotlib

**Install:** `pip install numpy pandas matplotlib`

---

## Expected Outputs

### Console Output
- Real-time progress: `Run 1/3... ✓ (Swap: 1.7s, Inversion: 1.8s)`
- Results table: Distances, convergence points, improvements
- Statistical analysis (detailed_analysis.py only)

### Generated Files
- `mutation_comparison.png` (120KB) - Side-by-side convergence plots
- All scripts generate their own output files

---

## Customization Workflow

**1. Use your own dataset:**
```python
import pandas as pd
df = pd.read_csv('your_data.csv')
coords = df[['lat', 'lon']].values
results = benchmark_mutations(coords, "My Dataset")
```

**2. Test different mutation operators:**
```python
def custom_mutation(tour):
    # Your implementation
    return modified_tour

run_ga(dist_matrix, custom_mutation)
```

**3. Adjust visualization:**
```python
# In tsp_mutation_benchmark.py, line 180-190
fig, axes = plt.subplots(2, 2, figsize=(16, 10))  # 2×2 grid
ax.set_yscale('log')  # Log scale
```

---

## Troubleshooting

**Error: "No module named 'numpy'"**
```bash
pip install numpy pandas matplotlib
```

**Error: "Datasets not found"**
- Ensure `us_cities.csv` and `world_capitals.csv` are in `/mnt/user-data/uploads/`

**Plot not generated:**
- Check write permissions on `/mnt/user-data/outputs/`
- Verify matplotlib backend: `python3 -c "import matplotlib; print(matplotlib.get_backend())"`

**Slow execution:**
- Reduce `sample_size` (line 172): `sample_size=30`
- Reduce `generations` (line 75): `generations=100`
- Reduce `n_runs` (line 172): `n_runs=1`

---

## Next Steps

1. **Read `README.md`** for full context
2. **Run `tsp_mutation_benchmark.py`** for main results
3. **Run `detailed_analysis.py`** for statistical insights
4. **Review `usage_examples.py`** for integration patterns
5. **Customize** for your specific use case

---

Generated: 2026-01-17  
Project: TSP Mutation Operator Analysis
