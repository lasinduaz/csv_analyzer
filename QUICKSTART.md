# Quick Start Guide 🚀

## Getting Started with CSV Analyzer

### 1. Installation

```bash
# Install dependencies
pip install -r requirement.txt
```

### 2. Running the Application

#### Option A: Interactive Menu (Recommended for beginners)
```bash
python menu.py
```

This launches a user-friendly menu where you can:
- Load CSV files
- Perform analyses step-by-step
- Create visualizations
- Export results

#### Option B: Simple Script
```bash
python main.py
```

Then either:
- Type `menu` to launch the interactive menu
- Enter a CSV file path for quick analysis

#### Option C: Use as Library
```python
import analyzer
import visualizer

# Load and analyze
df = analyzer.load_csv('your_file.csv')
summary = analyzer.get_summary(df)
print(summary)

# Create visualizations
visualizer.plot_correlation_heatmap(df, 'heatmap.png')
```

### 3. First Steps

1. **Load a CSV file**: 
   - From menu: Select option 1
   - Or provide file path when prompted

2. **View Summary**:
   - See row/column counts
   - Check data types
   - View memory usage

3. **Check Data Quality**:
   - Missing values
   - Duplicates
   - Outliers

4. **Clean Your Data**:
   - Remove or impute missing values
   - Handle outliers
   - Remove duplicates

5. **Analyze**:
   - Statistical summaries
   - Correlation analysis
   - Group operations

6. **Visualize**:
   - Create plots
   - Generate dashboards
   - Save images

7. **Export**:
   - Save cleaned data
   - Generate reports
   - Multiple formats

### 4. Common Tasks

#### Clean Data
```python
import analyzer

df = analyzer.load_csv('data.csv')

# Drop rows with missing values
cleaned = analyzer.clean_data(df, method='drop')

# Or fill with mean
cleaned = analyzer.clean_data(df, method='simple', strategy='mean')

# Or use KNN imputation
cleaned = analyzer.clean_data(df, method='knn')
```

#### Create Visualizations
```python
import visualizer

# Single plots
visualizer.plot_histogram(df, 'column_name', 'output.png')
visualizer.plot_correlation_heatmap(df, 'heatmap.png')

# Complete dashboard
visualizer.create_visualization_dashboard(df, 'viz_folder')
```

#### Export Results
```python
import exporter

# Different formats
exporter.export_to_csv(df, 'output.csv')
exporter.export_to_excel(df, 'output.xlsx')
exporter.export_to_json(df, 'output.json')

# HTML report
analysis_data = {'summary': 'data'}
exporter.export_to_html(df, analysis_data, 'report.html')
```

### 5. Configuration

Edit `config.yaml` to customize:

```yaml
general:
  default_output_dir: my_exports  # Change export directory
  log_level: DEBUG                # Change logging level

visualization:
  dpi: 300                        # Image quality
  figure_size: [12, 8]           # Plot size
```

### 6. Tips

✅ **DO:**
- Check for missing values before analysis
- Use interactive menu for exploration
- Save your work regularly
- Review the HTML reports for comprehensive overview

❌ **DON'T:**
- Skip data cleaning steps
- Ignore outliers without investigation
- Use drop method if you have too many missing values

### 7. Running Tests

```bash
# Run all tests
pytest test_analyzer.py -v

# Run specific test
pytest test_analyzer.py::TestAnalyzer::test_load_csv_success -v
```

### 8. Getting Help

- Check `README.md` for detailed documentation
- Review code examples in the files
- Check logs in `logs/` directory for errors

### 9. Example Workflow

```python
import analyzer
import visualizer
import exporter

# 1. Load data
df = analyzer.load_csv('sales_data.csv')

# 2. Explore
summary = analyzer.get_summary(df)
missing = analyzer.get_missing_values(df)
print(f"Dataset: {summary['rows']} rows, {summary['columns']} columns")
print(f"Missing values:\n{missing}")

# 3. Clean
df = analyzer.clean_data(df, method='knn')

# 4. Analyze
outliers = analyzer.detect_outliers(df, 'price', method='iqr')
corr = analyzer.get_correlation_matrix(df)

# 5. Visualize
visualizer.create_visualization_dashboard(df, 'output/viz')

# 6. Export
analysis_data = {
    'summary': summary,
    'outliers': outliers['count'],
    'correlation': corr
}
exporter.export_to_html(df, analysis_data, 'output/report.html')
exporter.export_to_excel(df, 'output/cleaned_data.xlsx')

print("✓ Analysis complete!")
```

### 10. Troubleshooting

**Problem**: Module not found error
- **Solution**: Run `pip install -r requirement.txt`

**Problem**: File not loading
- **Solution**: Check file path, ensure CSV format is valid

**Problem**: Memory error with large files
- **Solution**: Use data type conversion or load only specific columns

**Problem**: Visualization not showing
- **Solution**: Provide output_file parameter to save instead of display

---

**Need more help?** Check the full [README.md](README.md) or open an issue!
