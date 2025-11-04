# My Data Projects

A Python data science project template for exploratory data analysis and machine learning experiments.

## Current Project: World Happiness Report (2015-2024)

This project analyzes the [World Happiness Report dataset](https://www.kaggle.com/datasets/yadiraespinoza/world-happiness-2015-2024) from Kaggle, exploring factors that contribute to happiness across different countries over time.

**Key Areas of Analysis:**
- Happiness trends from 2015 to 2024
- Factors influencing happiness (GDP, social support, life expectancy, freedom, etc.)
- Regional comparisons
- Correlation analysis between economic and social factors
- Top and bottom performing countries

**To get started with this dataset:**
1. Follow the Kaggle setup instructions in `KAGGLE_SETUP.md`
2. Run `python scripts/download_data.py` to download the dataset
3. Open `notebooks/02_world_happiness_analysis.ipynb` to begin analysis

## Project Structure

```
my-data-projects/
├── data/
│   ├── raw/            # Original, immutable data
│   ├── processed/      # Cleaned and transformed data
│   └── external/       # Data from external sources
├── notebooks/          # Jupyter notebooks for exploration
├── scripts/            # Utility scripts (e.g., data download)
├── src/                # Source code for reusable modules
├── outputs/
│   ├── figures/        # Generated plots and visualizations
│   └── reports/        # Generated reports and analysis
├── requirements.txt    # Python dependencies
├── KAGGLE_SETUP.md    # Kaggle API setup instructions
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
- **kaggle** - Download datasets from Kaggle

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
