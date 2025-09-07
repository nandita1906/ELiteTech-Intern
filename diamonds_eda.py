# Task 1: Interactive EDA on Diamonds Dataset
# Author: Nandita Roy

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go

# Load dataset
diamonds = sns.load_dataset('diamonds')

# Basic Overview
print(diamonds.info())
print(diamonds.head())

# Descriptive Statistics
print(diamonds.describe())

# Checking missing values
print(diamonds.isnull().sum())

# Interactive Distribution of Price
fig_price = px.histogram(diamonds, x='price', nbins=50, marginal="box",
                         title="Distribution of Diamond Prices")
fig_price.show()

# Boxplot Price vs Cut
fig_cut = px.box(diamonds, x='cut', y='price', color='cut', title="Price vs Cut")
fig_cut.show()

# Correlation Heatmap
corr = diamonds.corr()
heatmap_fig = go.Figure(data=go.Heatmap(z=corr.values, x=corr.columns, y=corr.columns,
                                        colorscale='RdBu', colorbar=dict(title='Correlation')))
heatmap_fig.show()

# Scatter Plot Carat vs Price
scatter_fig = px.scatter(diamonds, x='carat', y='price', color='cut', title="Carat vs Price")
scatter_fig.show()

# Count Plot of Cuts
cut_count = px.bar(diamonds['cut'].value_counts().reset_index(), x='index', y='cut',
                   labels={'index':'Cut','cut':'Count'}, title="Count of Diamonds by Cut")
cut_count.show()
