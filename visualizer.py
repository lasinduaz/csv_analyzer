"""
Visualization module for CSV Analyzer
Provides various plotting functions for data visualization
"""
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)


def plot_histogram(df, column, bins=30, output_file=None):
    """
    Plot histogram for a numerical column
    
    Args:
        df: pandas DataFrame
        column: column name to plot
        bins: number of bins for histogram
        output_file: path to save the plot (optional)
    """
    try:
        if column not in df.columns:
            logger.error(f"Column '{column}' not found in DataFrame")
            return False
        
        if not pd.api.types.is_numeric_dtype(df[column]):
            logger.error(f"Column '{column}' is not numeric")
            return False
        
        plt.figure(figsize=(10, 6))
        plt.hist(df[column].dropna(), bins=bins, edgecolor='black', alpha=0.7)
        plt.xlabel(column)
        plt.ylabel('Frequency')
        plt.title(f'Histogram of {column}')
        plt.grid(True, alpha=0.3)
        
        if output_file:
            plt.savefig(output_file, dpi=300, bbox_inches='tight')
            logger.info(f"Histogram saved to {output_file}")
        else:
            plt.show()
        
        plt.close()
        return True
    except Exception as e:
        logger.error(f"Error plotting histogram: {e}")
        return False


def plot_correlation_heatmap(df, output_file=None):
    """
    Plot correlation heatmap for numerical columns
    
    Args:
        df: pandas DataFrame
        output_file: path to save the plot (optional)
    """
    try:
        # Select only numerical columns
        numerical_df = df.select_dtypes(include=[np.number])
        
        if numerical_df.empty:
            logger.error("No numerical columns found for correlation")
            return False
        
        # Calculate correlation matrix
        corr_matrix = numerical_df.corr()
        
        plt.figure(figsize=(12, 10))
        sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0,
                   square=True, linewidths=1, cbar_kws={"shrink": 0.8},
                   fmt='.2f')
        plt.title('Correlation Heatmap')
        plt.tight_layout()
        
        if output_file:
            plt.savefig(output_file, dpi=300, bbox_inches='tight')
            logger.info(f"Correlation heatmap saved to {output_file}")
        else:
            plt.show()
        
        plt.close()
        return True
    except Exception as e:
        logger.error(f"Error plotting correlation heatmap: {e}")
        return False


def plot_box_plot(df, column, output_file=None):
    """
    Plot box plot for a numerical column
    
    Args:
        df: pandas DataFrame
        column: column name to plot
        output_file: path to save the plot (optional)
    """
    try:
        if column not in df.columns:
            logger.error(f"Column '{column}' not found in DataFrame")
            return False
        
        if not pd.api.types.is_numeric_dtype(df[column]):
            logger.error(f"Column '{column}' is not numeric")
            return False
        
        plt.figure(figsize=(10, 6))
        sns.boxplot(y=df[column].dropna())
        plt.ylabel(column)
        plt.title(f'Box Plot of {column}')
        plt.grid(True, alpha=0.3)
        
        if output_file:
            plt.savefig(output_file, dpi=300, bbox_inches='tight')
            logger.info(f"Box plot saved to {output_file}")
        else:
            plt.show()
        
        plt.close()
        return True
    except Exception as e:
        logger.error(f"Error plotting box plot: {e}")
        return False


def plot_all_histograms(df, output_dir='visualizations'):
    """
    Plot histograms for all numerical columns
    
    Args:
        df: pandas DataFrame
        output_dir: directory to save plots
    """
    try:
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        
        numerical_cols = df.select_dtypes(include=[np.number]).columns
        
        if len(numerical_cols) == 0:
            logger.warning("No numerical columns to plot")
            return False
        
        for col in numerical_cols:
            output_file = f"{output_dir}/histogram_{col}.png"
            plot_histogram(df, col, output_file=output_file)
        
        logger.info(f"All histograms saved to {output_dir}")
        return True
    except Exception as e:
        logger.error(f"Error plotting all histograms: {e}")
        return False


def plot_all_box_plots(df, output_dir='visualizations'):
    """
    Plot box plots for all numerical columns
    
    Args:
        df: pandas DataFrame
        output_dir: directory to save plots
    """
    try:
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        
        numerical_cols = df.select_dtypes(include=[np.number]).columns
        
        if len(numerical_cols) == 0:
            logger.warning("No numerical columns to plot")
            return False
        
        for col in numerical_cols:
            output_file = f"{output_dir}/boxplot_{col}.png"
            plot_box_plot(df, col, output_file=output_file)
        
        logger.info(f"All box plots saved to {output_dir}")
        return True
    except Exception as e:
        logger.error(f"Error plotting all box plots: {e}")
        return False


def plot_scatter(df, x_column, y_column, output_file=None):
    """
    Plot scatter plot for two numerical columns
    
    Args:
        df: pandas DataFrame
        x_column: x-axis column name
        y_column: y-axis column name
        output_file: path to save the plot (optional)
    """
    try:
        if x_column not in df.columns or y_column not in df.columns:
            logger.error(f"One or both columns not found")
            return False
        
        plt.figure(figsize=(10, 6))
        plt.scatter(df[x_column], df[y_column], alpha=0.6)
        plt.xlabel(x_column)
        plt.ylabel(y_column)
        plt.title(f'Scatter Plot: {x_column} vs {y_column}')
        plt.grid(True, alpha=0.3)
        
        if output_file:
            plt.savefig(output_file, dpi=300, bbox_inches='tight')
            logger.info(f"Scatter plot saved to {output_file}")
        else:
            plt.show()
        
        plt.close()
        return True
    except Exception as e:
        logger.error(f"Error plotting scatter plot: {e}")
        return False


def plot_bar_chart(df, column, top_n=10, output_file=None):
    """
    Plot bar chart for categorical data (top N values)
    
    Args:
        df: pandas DataFrame
        column: column name to plot
        top_n: number of top values to show
        output_file: path to save the plot (optional)
    """
    try:
        if column not in df.columns:
            logger.error(f"Column '{column}' not found")
            return False
        
        value_counts = df[column].value_counts().head(top_n)
        
        plt.figure(figsize=(12, 6))
        value_counts.plot(kind='bar')
        plt.xlabel(column)
        plt.ylabel('Count')
        plt.title(f'Top {top_n} Values in {column}')
        plt.xticks(rotation=45, ha='right')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        if output_file:
            plt.savefig(output_file, dpi=300, bbox_inches='tight')
            logger.info(f"Bar chart saved to {output_file}")
        else:
            plt.show()
        
        plt.close()
        return True
    except Exception as e:
        logger.error(f"Error plotting bar chart: {e}")
        return False


def plot_missing_values(df, output_file=None):
    """
    Visualize missing values in the DataFrame
    
    Args:
        df: pandas DataFrame
        output_file: path to save the plot (optional)
    """
    try:
        missing = df.isnull().sum()
        missing = missing[missing > 0].sort_values(ascending=False)
        
        if len(missing) == 0:
            logger.info("No missing values to plot")
            return False
        
        plt.figure(figsize=(10, 6))
        missing.plot(kind='bar', color='salmon')
        plt.xlabel('Columns')
        plt.ylabel('Number of Missing Values')
        plt.title('Missing Values by Column')
        plt.xticks(rotation=45, ha='right')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        if output_file:
            plt.savefig(output_file, dpi=300, bbox_inches='tight')
            logger.info(f"Missing values plot saved to {output_file}")
        else:
            plt.show()
        
        plt.close()
        return True
    except Exception as e:
        logger.error(f"Error plotting missing values: {e}")
        return False


def create_visualization_dashboard(df, output_dir='visualizations'):
    """
    Create a complete visualization dashboard with all plots
    
    Args:
        df: pandas DataFrame
        output_dir: directory to save all plots
    """
    try:
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        
        # Correlation heatmap
        plot_correlation_heatmap(df, f"{output_dir}/correlation_heatmap.png")
        
        # Missing values
        plot_missing_values(df, f"{output_dir}/missing_values.png")
        
        # All histograms
        plot_all_histograms(df, output_dir)
        
        # All box plots
        plot_all_box_plots(df, output_dir)
        
        logger.info(f"Complete visualization dashboard created in {output_dir}")
        return True
    except Exception as e:
        logger.error(f"Error creating visualization dashboard: {e}")
        return False
