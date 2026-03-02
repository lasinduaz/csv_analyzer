"""
Export module for CSV Analyzer
Handles exporting data and analysis to various formats
"""
import pandas as pd
import json
import logging
from pathlib import Path
from datetime import datetime
from jinja2 import Template

logger = logging.getLogger(__name__)


def export_to_csv(df, filename='output.csv'):
    """
    Export DataFrame to CSV
    
    Args:
        df: pandas DataFrame
        filename: output file name
    """
    try:
        df.to_csv(filename, index=False)
        logger.info(f"Data exported to CSV: {filename}")
        return True
    except Exception as e:
        logger.error(f"Error exporting to CSV: {e}")
        return False


def export_to_excel(df, filename='output.xlsx', sheet_name='Data'):
    """
    Export DataFrame to Excel
    
    Args:
        df: pandas DataFrame
        filename: output file name
        sheet_name: Excel sheet name
    """
    try:
        with pd.ExcelWriter(filename, engine='xlsxwriter') as writer:
            df.to_excel(writer, sheet_name=sheet_name, index=False)
            
            # Auto-adjust columns' width
            worksheet = writer.sheets[sheet_name]
            for i, col in enumerate(df.columns):
                max_len = max(df[col].astype(str).str.len().max(), len(col)) + 2
                worksheet.set_column(i, i, min(max_len, 50))
        
        logger.info(f"Data exported to Excel: {filename}")
        return True
    except Exception as e:
        logger.error(f"Error exporting to Excel: {e}")
        return False


def export_to_json(df, filename='output.json', orient='records'):
    """
    Export DataFrame to JSON
    
    Args:
        df: pandas DataFrame
        filename: output file name
        orient: JSON orientation ('records', 'index', 'columns', etc.)
    """
    try:
        df.to_json(filename, orient=orient, indent=2)
        logger.info(f"Data exported to JSON: {filename}")
        return True
    except Exception as e:
        logger.error(f"Error exporting to JSON: {e}")
        return False


def export_analysis_report(analysis_data, filename='analysis_report.txt'):
    """
    Export analysis results to a text file
    
    Args:
        analysis_data: dictionary containing analysis results
        filename: output file name
    """
    try:
        with open(filename, 'w') as f:
            f.write("=" * 60 + "\n")
            f.write("CSV ANALYSIS REPORT\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 60 + "\n\n")
            
            for key, value in analysis_data.items():
                f.write(f"\n{key.upper()}\n")
                f.write("-" * 60 + "\n")
                f.write(str(value) + "\n")
        
        logger.info(f"Analysis report exported: {filename}")
        return True
    except Exception as e:
        logger.error(f"Error exporting analysis report: {e}")
        return False


def export_to_html(df, analysis_data, filename='report.html'):
    """
    Export DataFrame and analysis to HTML report
    
    Args:
        df: pandas DataFrame
        analysis_data: dictionary containing analysis results
        filename: output file name
    """
    try:
        html_template = """
<!DOCTYPE html>
<html>
<head>
    <title>CSV Analysis Report</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 40px;
            background-color: #f5f5f5;
        }
        .header {
            background-color: #2c3e50;
            color: white;
            padding: 20px;
            border-radius: 5px;
        }
        .section {
            background-color: white;
            margin: 20px 0;
            padding: 20px;
            border-radius: 5px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        h1, h2 {
            margin-top: 0;
        }
        table {
            border-collapse: collapse;
            width: 100%;
            margin: 10px 0;
        }
        th, td {
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }
        th {
            background-color: #3498db;
            color: white;
        }
        tr:nth-child(even) {
            background-color: #f2f2f2;
        }
        .stat-box {
            display: inline-block;
            background-color: #ecf0f1;
            padding: 15px;
            margin: 10px;
            border-radius: 5px;
            min-width: 200px;
        }
        .stat-label {
            font-weight: bold;
            color: #2c3e50;
        }
        .stat-value {
            font-size: 24px;
            color: #3498db;
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>CSV Analysis Report</h1>
        <p>Generated: {{ timestamp }}</p>
    </div>
    
    <div class="section">
        <h2>Dataset Overview</h2>
        <div class="stat-box">
            <div class="stat-label">Total Rows</div>
            <div class="stat-value">{{ rows }}</div>
        </div>
        <div class="stat-box">
            <div class="stat-label">Total Columns</div>
            <div class="stat-value">{{ columns }}</div>
        </div>
        <div class="stat-box">
            <div class="stat-label">Missing Values</div>
            <div class="stat-value">{{ missing_total }}</div>
        </div>
    </div>
    
    <div class="section">
        <h2>Column Information</h2>
        {{ column_info_table }}
    </div>
    
    <div class="section">
        <h2>Statistical Summary</h2>
        {{ statistics_table }}
    </div>
    
    <div class="section">
        <h2>Data Preview (First 10 Rows)</h2>
        {{ data_preview }}
    </div>
    
    <div class="section">
        <h2>Missing Values by Column</h2>
        {{ missing_values_table }}
    </div>
</body>
</html>
"""
        
        template = Template(html_template)
        
        # Prepare data
        column_info = pd.DataFrame({
            'Column': df.columns,
            'Type': df.dtypes.values,
            'Non-Null Count': df.count().values,
            'Unique Values': df.nunique().values
        })
        
        missing_info = df.isnull().sum()
        missing_info = missing_info[missing_info > 0]
        
        # Render HTML
        html_content = template.render(
            timestamp=datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            rows=len(df),
            columns=len(df.columns),
            missing_total=df.isnull().sum().sum(),
            column_info_table=column_info.to_html(index=False, classes='data-table'),
            statistics_table=df.describe().to_html(classes='data-table'),
            data_preview=df.head(10).to_html(index=False, classes='data-table'),
            missing_values_table=missing_info.to_frame('Missing Count').to_html(classes='data-table') if len(missing_info) > 0 else '<p>No missing values found!</p>'
        )
        
        with open(filename, 'w') as f:
            f.write(html_content)
        
        logger.info(f"HTML report exported: {filename}")
        return True
    except Exception as e:
        logger.error(f"Error exporting to HTML: {e}")
        return False


def export_multiple_sheets_excel(data_dict, filename='multi_sheet_report.xlsx'):
    """
    Export multiple DataFrames to different sheets in Excel
    
    Args:
        data_dict: dictionary with sheet_name: dataframe pairs
        filename: output file name
    """
    try:
        with pd.ExcelWriter(filename, engine='xlsxwriter') as writer:
            for sheet_name, df in data_dict.items():
                df.to_excel(writer, sheet_name=sheet_name, index=False)
                
                # Format worksheet
                worksheet = writer.sheets[sheet_name]
                for i, col in enumerate(df.columns):
                    max_len = max(df[col].astype(str).str.len().max(), len(col)) + 2
                    worksheet.set_column(i, i, min(max_len, 50))
        
        logger.info(f"Multi-sheet Excel exported: {filename}")
        return True
    except Exception as e:
        logger.error(f"Error exporting multi-sheet Excel: {e}")
        return False


def export_complete_analysis(df, analysis_data, output_dir='exports'):
    """
    Export complete analysis in multiple formats
    
    Args:
        df: pandas DataFrame
        analysis_data: dictionary containing analysis results
        output_dir: directory for output files
    """
    try:
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        # Export cleaned data
        export_to_csv(df, f'{output_dir}/cleaned_data_{timestamp}.csv')
        export_to_excel(df, f'{output_dir}/cleaned_data_{timestamp}.xlsx')
        export_to_json(df, f'{output_dir}/cleaned_data_{timestamp}.json')
        
        # Export analysis report
        export_analysis_report(analysis_data, f'{output_dir}/analysis_report_{timestamp}.txt')
        export_to_html(df, analysis_data, f'{output_dir}/analysis_report_{timestamp}.html')
        
        logger.info(f"Complete analysis exported to {output_dir}")
        return True
    except Exception as e:
        logger.error(f"Error exporting complete analysis: {e}")
        return False


def export_summary_json(df, analysis_data, filename='summary.json'):
    """
    Export a comprehensive summary as JSON
    
    Args:
        df: pandas DataFrame
        analysis_data: dictionary containing analysis results
        filename: output file name
    """
    try:
        summary = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'dataset_info': {
                'rows': len(df),
                'columns': len(df.columns),
                'column_names': df.columns.tolist(),
                'dtypes': {col: str(dtype) for col, dtype in df.dtypes.items()},
                'memory_usage': f"{df.memory_usage(deep=True).sum() / 1024**2:.2f} MB"
            },
            'missing_values': df.isnull().sum().to_dict(),
            'analysis': analysis_data
        }
        
        with open(filename, 'w') as f:
            json.dump(summary, f, indent=2, default=str)
        
        logger.info(f"Summary JSON exported: {filename}")
        return True
    except Exception as e:
        logger.error(f"Error exporting summary JSON: {e}")
        return False
