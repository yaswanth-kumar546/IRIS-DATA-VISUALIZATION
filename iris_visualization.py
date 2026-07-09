"""
Iris Dataset Visualization

This script loads the Iris dataset and generates various visualizations
including pairplots, boxplots, correlation heatmaps, and violin plots.
"""

import seaborn as sns
import matplotlib.pyplot as plt
from sklearn import datasets
import pandas as pd

def load_data():
    """Loads the Iris dataset and returns a pandas DataFrame."""
    iris = datasets.load_iris()
    df = pd.DataFrame(data=iris.data, columns=iris.feature_names)
    df['species'] = iris.target
    df['species'] = df['species'].map({0: 'setosa', 1: 'versicolor', 2: 'virginica'})
    return df

def basic_info(df):
    """Prints basic information about the dataset."""
    print("Dataset shape:", df.shape)
    print("\nFirst 5 rows of the dataset:")
    print(df.head())

def plot_pairplot(df):
    """Generates a pairplot visualization."""
    sns.pairplot(df, hue="species", diag_kind="kde")
    plt.suptitle("Iris Dataset Pairplot", y=1.02)
    plt.show()

def plot_boxplot(df):
    """Generates a boxplot visualization for sepal length."""
    plt.figure(figsize=(10, 6))
    sns.boxplot(x="species", y="sepal length (cm)", data=df)
    plt.title("Sepal Length Distribution by Species")
    plt.show()

def plot_heatmap(df):
    """Generates a correlation heatmap."""
    plt.figure(figsize=(8, 6))
    # Exclude the non-numeric 'species' column for correlation
    numeric_df = df.drop("species", axis=1)
    sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Feature Correlation Heatmap")
    plt.show()

def plot_violinplot(df):
    """Generates a violin plot for petal length."""
    plt.figure(figsize=(10, 6))
    sns.violinplot(x="species", y="petal length (cm)", data=df)
    plt.title("Petal Length Distribution by Species")
    plt.show()

def main():
    # Set the visual style for better aesthetics
    sns.set_theme(style="whitegrid", palette="pastel")
    
    # Load data
    df = load_data()
    
    # Display basic info
    basic_info(df)
    
    # Generate visualizations sequentially
    print("\nGenerating Pairplot...")
    plot_pairplot(df)
    
    print("Generating Boxplot...")
    plot_boxplot(df)
    
    print("Generating Heatmap...")
    plot_heatmap(df)
    
    print("Generating Violin plot...")
    plot_violinplot(df)

if __name__ == "__main__":
    main()
