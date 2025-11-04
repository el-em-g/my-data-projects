# My Data Projects

A Python data science project template for exploratory data analysis and machine learning experiments.

## Project Structure

```
my-data-projects/
├── data/
│   ├── raw/            # Original, immutable data
│   ├── processed/      # Cleaned and transformed data
│   └── external/       # Data from external sources
├── notebooks/          # Jupyter notebooks for exploration
├── src/                # Source code for reusable modules
├── outputs/
│   ├── figures/        # Generated plots and visualizations
│   └── reports/        # Generated reports and analysis
├── requirements.txt    # Python dependencies
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone <repository-url>
cd my-data-projects
```

### 2. Create a virtual environment

```bash
# Using venv
python -m venv venv

# Activate on Linux/Mac
source venv/bin/activate

# Activate on Windows
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Launch Jupyter

```bash
jupyter notebook
```

Then open `notebooks/01_getting_started.ipynb` to see examples and start your analysis.

## Installed Libraries

- **numpy** - Numerical computing
- **pandas** - Data manipulation and analysis
- **matplotlib** - Basic plotting
- **seaborn** - Statistical data visualization
- **jupyter** - Interactive notebooks
- **scikit-learn** - Machine learning
- **scipy** - Scientific computing
- **plotly** - Interactive visualizations

## Getting Started

1. Place your raw data in `data/raw/`
2. Create a new notebook in `notebooks/` for your analysis
3. Save processed data to `data/processed/`
4. Export plots to `outputs/figures/`
5. Write reusable functions in `src/` modules

## Best Practices

- Keep raw data immutable - never modify files in `data/raw/`
- Document your analysis steps in notebooks
- Use meaningful names for notebooks (e.g., `01_data_cleaning.ipynb`, `02_exploratory_analysis.ipynb`)
- Extract frequently used code into modules in `src/`
- Commit notebooks with cleared outputs to keep repository clean

## Tips

- Clear notebook outputs before committing: `jupyter nbconvert --clear-output --inplace notebooks/*.ipynb`
- Use `pd.set_option('display.max_columns', None)` to see all columns in DataFrames
- Save important plots: `plt.savefig('outputs/figures/my_plot.png', dpi=300, bbox_inches='tight')`
