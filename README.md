# 📊 Seaborn Streamlit App

An interactive web app that shows **14 Seaborn plots** of the built-in `tips` data set. Pick one plot from a drop-down list, or view them all on one page.

![The app showing the plot selector and a scatter plot of total bill vs tip](images/app.png)

## ✨ Plots

| Plot | What it shows |
|---|---|
| Scatter | Total bill vs tip, by time and party size |
| Line | Total bill vs party size, by sex |
| Bar | Average total bill by day and sex |
| Box | Tips by day and smoker |
| Violin | Tips by day, split by lunch and dinner |
| Count | Number of visits by day and smoker |
| Regression | Total bill vs tip with a fitted line |
| Histogram | Spread of total bills |
| Pair | Total bill, tip and size against each other |
| Cat | Average tip by day and sex |
| Joint | Total bill vs tip with each variable's spread |
| Facet | Total bill histograms by time and smoker |
| Strip | Individual tips by day and sex |
| KDE | Smoothed spread of total bills by sex |

## 📁 Files

| File | Purpose |
|---|---|
| `sns-app.py` | The Streamlit app |
| `graphs.ipynb` | Notebook used to try the plots, using the `tips` and `titanic` data sets |

## 🚀 Getting started

**1. Clone the repository**

```bash
git clone https://github.com/mgm-murali-ai/SEABORN_STREAMLIT_APP.git
cd SEABORN_STREAMLIT_APP
```

**2. Create a virtual environment** (optional, recommended)

```bash
python -m venv .venv
```

Activate it on Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

Or on macOS and Linux:

```bash
source .venv/bin/activate
```

**3. Install the packages**

```bash
pip install streamlit seaborn matplotlib pandas numpy
```

**4. Run the app**

```bash
python -m streamlit run sns-app.py
```

The app opens at `http://localhost:8501`.

> The first run needs an internet connection, because Seaborn downloads the `tips` data set.

To open the notebook, use VS Code with the Jupyter extension, or run `pip install notebook` and then `jupyter notebook graphs.ipynb`.

## 🧠 How it works

Seaborn has two kinds of plot functions, and the app handles them differently:

- **Axes-level** functions, such as `scatterplot` and `boxplot`, draw into a figure the app creates, using `ax=`.
- **Figure-level** functions, such as `pairplot`, `catplot`, `jointplot` and `FacetGrid`, create their own figure, which the app then displays.

The selected menu item is turned into a function name. For example, `KDE Plot: Total Bill by Sex` calls `kde_plot`.

## 🛠️ Tested with

Python 3.15, Streamlit 1.68.0, Seaborn 0.13.2, Matplotlib 3.11.2, pandas 3.0.6, NumPy 2.5.5
