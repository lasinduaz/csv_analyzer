"""
CSV Analyzer - Main Entry Point
Enhanced version with logging and configuration support
"""
import sys
from pathlib import Path

# Import modules
import analyzer
import visualizer
import exporter
import logger_config
import config_manager

# Setup logging
log_file = logger_config.setup_logging()

# Get logger
logger = logger_config.get_logger(__name__)

# Load configuration
config = config_manager.get_config()

def main():
    """Main function with enhanced features"""
    logger.info("Starting CSV Analyzer")
    
    print("\n" + "=" * 60)
    print(" " * 20 + "CSV ANALYZER")
    print("=" * 60 + "\n")
    
    # Get file input
    print("Enter CSV file path (or 'menu' for interactive mode):")
    user_input = input().strip()
    
    if user_input.lower() == 'menu':
        # Launch interactive menu
        logger.info("Launching interactive menu")
        from menu import CSVAnalyzerMenu
        menu = CSVAnalyzerMenu()
        menu.run()
        return
    
    # Load CSV file
    file_path = user_input
    logger.info(f"Loading file: {file_path}")
    df = analyzer.load_csv(file_path)
    
    if df is None:
        logger.error("Failed to load CSV file")
        print("\n❌ Failed to load CSV file. Exiting...")
        sys.exit(1)
    
    logger.info(f"Successfully loaded: {len(df)} rows, {len(df.columns)} columns")
    
    # Get summary
    summary = analyzer.get_summary(df)
    print("\n" + "=" * 60)
    print("DATASET SUMMARY")
    print("=" * 60)
    print(f"Rows: {summary['rows']}")
    print(f"Columns: {summary['columns']}")
    print(f"Memory Usage: {summary['memory_usage_mb']} MB")
    print(f"\nColumn Names: {', '.join(summary['column_names'])}")
    print(f"\nData Types:\n{summary['data_types']}")
    
    # Check missing values
    print("\n" + "=" * 60)
    print("MISSING VALUES")
    print("=" * 60)
    missing_values = analyzer.get_missing_values(df)
    if len(missing_values) == 0:
        print("✓ No missing values found!")
    else:
        print(missing_values)
    
    # Get statistics
    print("\n" + "=" * 60)
    print("STATISTICAL SUMMARY")
    print("=" * 60)
    statistics = analyzer.get_statistics(df)
    print(statistics)
    
    # Check duplicates
    print("\n" + "=" * 60)
    print("DUPLICATE ROWS")
    print("=" * 60)
    duplicates = analyzer.get_duplicates(df)
    print(f"Number of duplicate rows: {duplicates['count']}")
    
    # Unique values
    print("\n" + "=" * 60)
    print("UNIQUE VALUES PER COLUMN")
    print("=" * 60)
    unique_values = analyzer.get_unique_values(df)
    print(unique_values)
    
    # Correlation matrix
    print("\n" + "=" * 60)
    print("CORRELATION MATRIX")
    print("=" * 60)
    corr_matrix = analyzer.get_correlation_matrix(df)
    if corr_matrix is not None:
        print(corr_matrix)
    
    # Ask about data cleaning
    print("\n" + "=" * 60)
    print("DATA CLEANING")
    print("=" * 60)
    if len(missing_values) > 0:
        print("Missing values detected. Would you like to clean the data?")
        print("1. Drop rows with missing values")
        print("2. Fill with mean (numeric columns)")
        print("3. KNN imputation")
        print("4. Skip cleaning")
        
        choice = input("\nEnter choice (1-4): ").strip()
        
        if choice == '1':
            df = analyzer.clean_data(df, method='drop')
            print(f"✓ Cleaned: {len(df)} rows remaining")
        elif choice == '2':
            df = analyzer.clean_data(df, method='simple', strategy='mean')
            print("✓ Missing values filled with mean")
        elif choice == '3':
            df = analyzer.clean_data(df, method='knn')
            print("✓ KNN imputation completed")
        else:
            print("Skipping data cleaning")
    
    # Create visualizations
    print("\n" + "=" * 60)
    print("VISUALIZATIONS")
    print("=" * 60)
    create_viz = input("Create visualizations? (y/n): ").strip().lower()
    
    if create_viz == 'y':
        viz_dir = config.get('general', 'default_visualization_dir')
        print(f"\nCreating visualizations in '{viz_dir}/'...")
        visualizer.create_visualization_dashboard(df, viz_dir)
        print(f"✓ Visualizations created in '{viz_dir}/' directory")
    
    # Export results
    print("\n" + "=" * 60)
    print("EXPORT RESULTS")
    print("=" * 60)
    export_choice = input("Export results? (y/n): ").strip().lower()
    
    if export_choice == 'y':
        export_dir = config.get('general', 'default_output_dir')
        Path(export_dir).mkdir(parents=True, exist_ok=True)
        
        # Prepare analysis data
        analysis_data = {
            'summary': summary,
            'missing_values': missing_values.to_dict() if len(missing_values) > 0 else {},
            'duplicates': duplicates['count'],
            'unique_values': unique_values.to_dict()
        }
        
        print(f"\nExporting to '{export_dir}/'...")
        
        # Export cleaned data
        exporter.export_to_csv(df, f'{export_dir}/cleaned_data.csv')
        exporter.export_to_excel(df, f'{export_dir}/cleaned_data.xlsx')
        
        # Export analysis reports
        exporter.export_analysis_report(analysis_data, f'{export_dir}/analysis_report.txt')
        exporter.export_to_html(df, analysis_data, f'{export_dir}/analysis_report.html')
        
        print(f"✓ Results exported to '{export_dir}/' directory")
    
    print("\n" + "=" * 60)
    print("ANALYSIS COMPLETE!")
    print("=" * 60)
    print(f"\nLog file: {log_file}")
    print("Thank you for using CSV Analyzer!\n")
    
    logger.info("Analysis completed successfully")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nAnalysis interrupted by user")
        logger.info("Analysis interrupted by user")
        sys.exit(0)
    except Exception as e:
        logger.exception(f"Unexpected error: {e}")
        print(f"\n❌ An error occurred: {e}")
        sys.exit(1)

