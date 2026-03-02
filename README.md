# CSV Analyzer 📊

A comprehensive Python application for analyzing, visualizing, and exporting CSV data with an interactive menu-driven interface.

## Features ✨

### Data Analysis
- **Basic Statistics**: View comprehensive statistical summaries
- **Missing Values**: Detect and visualize missing data
- **Duplicate Detection**: Find and analyze duplicate rows
- **Correlation Analysis**: Calculate and visualize correlation matrices
- **Outlier Detection**: Identify outliers using IQR or Z-score methods
- **Unique Values**: Count unique values per column
- **Time Series Analysis**: Analyze temporal data patterns

### Data Cleaning
- **Multiple Imputation Strategies**:
  - Drop missing values
  - Forward/Backward fill
  - Simple imputation (mean, median, mode)
  - KNN imputation
- **Data Type Conversion**: Convert column data types
- **Duplicate Removal**: Remove duplicate rows
- **Filtering**: Filter data based on conditions
- **Sorting**: Sort data by columns
- **Column Selection**: Select specific columns

### Data Visualization
- **Histograms**: Distribution analysis for numerical columns
- **Box Plots**: Detect outliers and view data distribution
- **Correlation Heatmaps**: Visualize relationships between variables
- **Scatter Plots**: Analyze relationships between two variables
- **Bar Charts**: Visualize categorical data
- **Missing Values Plot**: Visual representation of missing data
- **Automated Dashboard**: Generate complete visualization dashboard

### Data Export
- **Multiple Formats**: CSV, Excel, JSON
- **HTML Reports**: Beautiful, interactive HTML reports
- **Text Reports**: Detailed analysis reports
- **Multi-sheet Excel**: Export different analyses to separate sheets
- **Visualization Export**: Save all plots as high-resolution images

### Advanced Features
- **Interactive Menu System**: User-friendly command-line interface
- **Configuration Management**: Customize settings via YAML config
- **Logging System**: Comprehensive logging to file and console
- **Data Merging**: Combine multiple CSV files
- **Group Operations**: Perform group-by aggregations
- **Memory Efficient**: Handle large files efficiently

## Installation 🚀

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup

1. Clone or download this repository

2. Navigate to the project directory:
```bash
cd csv_analyzer
```

3. Install required dependencies:
```bash
pip install -r requirement.txt
```

## Usage 💻

### Interactive Menu (Recommended)

Run the interactive menu system:
```bash
python menu.py
```

This will launch an easy-to-use menu interface where you can:
1. Load CSV files
2. Perform various analyses
3. Create visualizations
4. Export results in multiple formats

### Programmatic Usage

You can also use the modules directly in your Python scripts:

```python
import analyzer
import visualizer
import exporter

# Load CSV file
df = analyzer.load_csv('your_file.csv')

# Get summary statistics
summary = analyzer.get_summary(df)
print(summary)

# Detect outliers
outliers = analyzer.detect_outliers(df, 'column_name', method='iqr')

# Create visualizations
visualizer.plot_correlation_heatmap(df, output_file='heatmap.png')
visualizer.plot_histogram(df, 'column_name', output_file='histogram.png')

# Clean data
cleaned_df = analyzer.clean_data(df, method='knn')

# Export results
exporter.export_to_excel(cleaned_df, 'cleaned_data.xlsx')
exporter.export_to_html(df, analysis_data, 'report.html')
```

## Project Structure 📁

```
csv_analyzer/
├── analyzer.py          # Core analysis functions
├── visualizer.py        # Visualization functions
├── exporter.py          # Export functions
├── menu.py             # Interactive menu system
├── logger_config.py    # Logging configuration
├── config_manager.py   # Configuration management
├── config.yaml         # Configuration file
├── test_analyzer.py    # Unit tests
├── requirement.txt     # Python dependencies
├── README.md          # This file
└── main.py            # Legacy main script
```

## Configuration ⚙️

Edit `config.yaml` to customize default settings:

```yaml
general:
  default_output_dir: exports
  default_visualization_dir: visualizations
  log_level: INFO

visualization:
  dpi: 300
  figure_size: [12, 8]
  color_palette: Set2

export:
  default_format: csv
  excel_engine: xlsxwriter
  include_index: false
```

## Testing 🧪

Run unit tests using pytest:

```bash
pytest test_analyzer.py -v
```

## Modules Description 📚

### analyzer.py
Core analysis module with functions for:
- Loading CSV files
- Statistical analysis
- Data cleaning and preprocessing
- Outlier detection
- Correlation analysis
- Data transformations

### visualizer.py
Visualization module providing:
- Various plot types (histograms, box plots, heatmaps, etc.)
- Customizable styling
- Batch visualization generation
- High-resolution image export

### exporter.py
Export module supporting:
- Multiple file formats (CSV, Excel, JSON)
- HTML report generation
- Multi-sheet Excel exports
- Comprehensive analysis reports

### menu.py
Interactive CLI with:
- Main menu and submenus
- Data loading and validation
- Step-by-step analysis workflow
- Export options

### logger_config.py
Logging system featuring:
- File and console logging
- Rotating log files
- Configurable log levels
- Decorator functions for logging

### config_manager.py
Configuration management:
- YAML/JSON config files
- Default settings
- Runtime configuration updates
- Config validation

## Examples 📝

### Example 1: Basic Analysis Workflow

```python
import analyzer
import visualizer

# Load data
df = analyzer.load_csv('sales_data.csv')

# View summary
summary = analyzer.get_summary(df)
print(f"Rows: {summary['rows']}, Columns: {summary['columns']}")

# Check for missing values
missing = analyzer.get_missing_values(df)
print(missing)

# Clean data
cleaned_df = analyzer.clean_data(df, method='simple', strategy='mean')

# Create visualization dashboard
visualizer.create_visualization_dashboard(cleaned_df, 'output/visualizations')
```

### Example 2: Outlier Detection and Removal

```python
import analyzer

df = analyzer.load_csv('data.csv')

# Detect outliers
outliers = analyzer.detect_outliers(df, 'price', method='iqr')
print(f"Found {outliers['count']} outliers ({outliers['percentage']:.2f}%)")

# Remove outliers
df_clean = df[~df.index.isin(outliers['outliers'].index)]
```

### Example 3: Advanced Filtering and Grouping

```python
import analyzer

df = analyzer.load_csv('sales_data.csv')

# Filter data
filtered = analyzer.filter_data(df, {
    'sales': ('>', 1000),
    'region': 'North'
})

# Group and aggregate
grouped = analyzer.group_data(filtered, 'category', {
    'sales': 'sum',
    'quantity': 'mean'
})
print(grouped)
```

## Contributing 🤝

Contributions are welcome! Please feel free to submit issues or pull requests.

## Dependencies 📦

- pandas >= 2.0.0
- numpy >= 1.24.0
- matplotlib >= 3.7.0
- seaborn >= 0.12.0
- openpyxl >= 3.1.0
- xlsxwriter >= 3.1.0
- plotly >= 5.14.0
- pyyaml >= 6.0
- pytest >= 7.3.0
- scipy >= 1.10.0
- jinja2 >= 3.1.2
- reportlab >= 4.0.0
- scikit-learn >= 1.3.0

## License 📄

This project is open source and available for educational purposes.

## Author ✍️

Created for CSV data analysis and visualization tasks.

## Changelog 📋

### Version 2.0 (Latest)
- ✅ Added interactive menu system
- ✅ Implemented comprehensive visualization module
- ✅ Added multiple export formats (CSV, Excel, JSON, HTML)
- ✅ Implemented advanced analysis features (outlier detection, correlation, etc.)
- ✅ Added logging system
- ✅ Implemented configuration management
- ✅ Created comprehensive unit tests
- ✅ Enhanced error handling throughout
- ✅ Added data cleaning with multiple imputation strategies
- ✅ Added time series analysis capabilities
- ✅ Added data merging and transformation features

### Version 1.0
- Basic CSV loading and analysis
- Simple statistics and missing value detection

## Support 💬

For issues, questions, or suggestions, please open an issue in the repository.

---

**Happy Analyzing! 📊✨**
