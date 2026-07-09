# Iris Data Visualization

This project loads the classic Iris dataset and generates various visualizations to help understand the data distribution and feature correlations.

## Visualizations Included
- **Pairplot:** Shows the bivariate relationships between each pair of features, color-coded by species.
- **Boxplot:** Displays the distribution and summary statistics of sepal length by species.
- **Correlation Heatmap:** Visualizes the linear correlation between different numerical features.
- **Violin Plot:** Shows the distribution and density of petal length by species.

## Project Structure
- `iris_visualization.py`: Main Python script containing the visualization code, structured cleanly into functions.
- `requirements.txt`: Python dependencies required to run the script.

## How to Run

1. **Install dependencies:**
   It is recommended to use a Python virtual environment. Install the required packages by running:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the script:**
   Execute the visualization script to see the dataset info and the generated plots:
   ```bash
   python iris_visualization.py
   ```
