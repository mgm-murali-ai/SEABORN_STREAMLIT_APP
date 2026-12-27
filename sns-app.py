import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sns.set_theme(style="whitegrid")
tips = sns.load_dataset("tips")
st.title("Mr. Murali's Seaborn Tips Dataset Visualization")
st.write("This is sample Streamlit app that visualizes the Tips dataset using Seaborn.")

selected_plot = st.selectbox("Available Plots:", [
    "Display all plots: Display All Plots",
    "Scatter Plot: Total Bill vs Tip",
    "Line Plot: Total Bill vs Size",
    "Bar Plot: Total Bill by Day",
    "Box Plot: Tip by Day",
    "Violin Plot: Tip by Day",
    "Count Plot: Day by Smoker",
    "Regression Plot: Total Bill vs Tip",
    "Histogram Plot: Total Bill by Time",
    "Pair Plot: Tips Dataset",
    "Cat Plot: Total Bill by Day and Sex",
    "Joint Plot: Total Bill vs Tip by Smoker",
    "Facet Plot: Total Bill vs Tip by Sex and Smoker",
    "Strip Plot: Tip by Day and Sex",
    "KDE Plot: Total Bill by Sex",
])
## -- Display Plot Function --
# this is the function to display a plot with a given title and plotting function
def display_plot(title, plot_func):
    st.subheader(title)
    if plot_func in (pair_plot, cat_plot, facet_plot, joint_plot):  # these create their own figure
        fig = plot_func().figure
    else:
        fig, ax = plt.subplots(figsize=(8, 6))
        plot_func(ax=ax)
    st.pyplot(fig)
    plt.close(fig)

## -- Plot Functions --
# 1. Scatter plot of total bill vs tip
def scatter_plot(ax):
    sns.scatterplot(data=tips, x="total_bill", y="tip", hue="time",size="size", palette="deep", ax=ax)
    ax.set_title("Scatter Plot: Total Bill vs Tip")

# 2. Line plot of total bill vs tip
def line_plot(ax):
    sns.lineplot(data=tips, x="size", y="total_bill", hue="sex",markers="o", ax=ax)
    ax.set_title("Line Plot: Total Bill vs Size")

# 3. Bar plot of total bill by day
def bar_plot(ax):
    sns.barplot(data=tips, x="day", y="total_bill", hue="sex", palette="muted", ax=ax)
    ax.set_title("Bar Plot: Total Bill by Day")

# 4. Box plot of total bill by day
def box_plot(ax):
    sns.boxplot(data=tips, x="day", y="tip", hue="smoker", palette="Set2", ax=ax)
    ax.set_title("Box Plot: Tip by Day")

# 5. Violin plot of tip by day
def violin_plot(ax):
    sns.violinplot(data=tips, x="day", y="tip", hue="time",split=True, palette="pastel", ax=ax)
    ax.set_title("Violin Plot: Tip by Day")

# 6. countplot
def count_plot(ax):
    sns.countplot(data=tips, x="day", hue="smoker", palette="dark", ax=ax)
    ax.set_title("Count Plot: Day by Smoker") 

# 7. Regression plot
def regression_plot(ax):
    sns.regplot(data=tips, x="total_bill", y="tip", scatter_kws={"s":50}, line_kws={"color":"red"}, ax=ax)
    ax.set_title("Regression Plot: Total Bill vs Tip")

# 8. Histogram plot
def histogram_plot(ax):
    sns.histplot(data=tips, x="total_bill", bins=20, kde=True, color="blue", ax=ax)
    ax.set_title("Histogram Plot: Total Bill by Time")

# 9. Pair plot
def pair_plot():
    g = sns.pairplot(data=tips, hue="sex", vars=["total_bill", "tip", "size"], palette="husl")
    g.figure.suptitle("Pair plot of Total Bill, Tip, and Size by Sex", y=1.02)
    return g

# 10 cat plot
def cat_plot():
    g = sns.catplot(data=tips, x="day", y="tip", hue="sex", kind="point", palette="bright")
    g.figure.suptitle("Cat Plot: Tip by Day and Sex", y=1.02)
    return g


# 11. joint plot
def joint_plot():
    g = sns.jointplot(data=tips, x="total_bill", y="tip", kind="scatter", hue="smoker", palette="coolwarm")
    g.figure.suptitle("Joint Plot: Total Bill vs Tip by Smoker", y=1.02)
    return g

# 12. Facet plot
def facet_plot():
    g = sns.FacetGrid(data=tips, col="time", row="smoker", margin_titles=True)
    g.map(sns.histplot, "total_bill", bins=20, kde=True).add_legend()
    g.figure.suptitle("Facet Plot: Total Bill vs Tip by Sex and Smoker", y=1.02)
    return g

# 13. Strip plot
def strip_plot(ax):
    sns.stripplot(data=tips, x="day", y="tip", hue="sex", jitter=True, palette="Set2", ax=ax)
    ax.set_title("Strip Plot: Tip by Day and Sex")

# 14. KDE plot
def kde_plot(ax):
    sns.kdeplot(data=tips, x="total_bill", hue="sex", fill=True, palette="tab10", ax=ax)
    ax.set_title("KDE Plot: Total Bill by Sex")

# 15. Display all plots
def display_all_plots():
    display_plot("Scatter Plot: Total Bill vs Tip", scatter_plot)
    display_plot("Line Plot: Total Bill vs Size", line_plot)
    display_plot("Bar Plot: Total Bill by Day", bar_plot)
    display_plot("Box Plot: Tip by Day", box_plot)
    display_plot("Violin Plot: Tip by Day", violin_plot)
    display_plot("Count Plot: Day by Smoker", count_plot)
    display_plot("Regression Plot: Total Bill vs Tip", regression_plot)
    display_plot("Histogram Plot: Total Bill by Time", histogram_plot)
    display_plot("Pair Plot: Tips Dataset", pair_plot)
    display_plot("Cat Plot: Total Bill by Day and Sex", cat_plot)
    display_plot("Joint Plot: Total Bill vs Tip by Smoker", joint_plot)
    display_plot("Facet Plot: Total Bill vs Tip by Sex and Smoker", facet_plot)
    display_plot("Strip Plot: Tip by Day and Sex", strip_plot)
    display_plot("KDE Plot: Total Bill by Sex", kde_plot)

# -- Display all plots --
# display_plot("Scatter Plot: Total Bill vs Tip", scatter_plot)
# display_plot("Line Plot: Total Bill vs Size", line_plot)
# display_plot("Bar Plot: Total Bill by Day", bar_plot)
# display_plot("Box Plot: Tip by Day", box_plot)
# display_plot("Violin Plot: Tip by Day", violin_plot)
# display_plot("Count Plot: Day by Smoker", count_plot)
# display_plot("Regression Plot: Total Bill vs Tip", regression_plot)
# display_plot("Histogram Plot: Total Bill by Time", histogram_plot)
# display_plot("Pair Plot: Tips Dataset", pair_plot)
# display_plot("Cat Plot: Total Bill by Day and Sex", cat_plot)
# display_plot("Strip Plot: Tip by Day and Sex", strip_plot)
# display_plot("KDE Plot: Total Bill by Sex", kde_plot)
func = globals()[selected_plot.split(":")[0].lower().replace(" ", "_")] # KDE Plot , func = kde_plot
if func is display_all_plots:
    func() # display_all_plots()
else:
    display_plot(selected_plot, func) # display_plot("KDE Plot: Total Bill by Sex",kde_plot)
