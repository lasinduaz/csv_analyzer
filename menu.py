"""
Interactive Menu System for CSV Analyzer
Provides a user-friendly menu-driven interface
"""
import os
import sys
from pathlib import Path
import logging
import analyzer
import visualizer
import exporter

logger = logging.getLogger(__name__)


class CSVAnalyzerMenu:
    def __init__(self):
        self.df = None
        self.file_path = None
        self.analysis_results = {}
    
    def clear_screen(self):
        """Clear the terminal screen"""
        os.system('clear' if os.name == 'posix' else 'cls')
    
    def print_header(self):
        """Print application header"""
        print("=" * 60)
        print(" " * 15 + "CSV ANALYZER")
        print("=" * 60)
        print()
    
    def print_menu(self):
        """Print main menu options"""
        self.print_header()
        print("MAIN MENU")
        print("-" * 60)
        print("1.  Load CSV File")
        print("2.  View Dataset Summary")
        print("3.  View Missing Values")
        print("4.  View Statistical Summary")
        print("5.  Check for Duplicates")
        print("6.  View Unique Values")
        print("7.  Detect Outliers")
        print("8.  View Correlation Matrix")
        print("9.  Filter Data")
        print("10. Sort Data")
        print("11. Group Data")
        print("12. Clean Data (Handle Missing Values)")
        print("13. Visualizations Menu")
        print("14. Export Menu")
        print("15. Advanced Analysis Menu")
        print("0.  Exit")
        print("-" * 60)
    
    def visualizations_menu(self):
        """Submenu for visualizations"""
        while True:
            self.clear_screen()
            self.print_header()
            print("VISUALIZATIONS MENU")
            print("-" * 60)
            print("1. Plot Histogram")
            print("2. Plot Correlation Heatmap")
            print("3. Plot Box Plot")
            print("4. Plot All Histograms")
            print("5. Plot All Box Plots")
            print("6. Plot Missing Values")
            print("7. Create Complete Visualization Dashboard")
            print("0. Back to Main Menu")
            print("-" * 60)
            
            choice = input("\nEnter your choice: ").strip()
            
            if choice == '0':
                break
            elif choice == '1':
                self.plot_histogram()
            elif choice == '2':
                self.plot_correlation_heatmap()
            elif choice == '3':
                self.plot_box_plot()
            elif choice == '4':
                self.plot_all_histograms()
            elif choice == '5':
                self.plot_all_box_plots()
            elif choice == '6':
                self.plot_missing_values()
            elif choice == '7':
                self.create_dashboard()
            else:
                print("Invalid choice!")
            
            input("\nPress Enter to continue...")
    
    def export_menu(self):
        """Submenu for export options"""
        while True:
            self.clear_screen()
            self.print_header()
            print("EXPORT MENU")
            print("-" * 60)
            print("1. Export to CSV")
            print("2. Export to Excel")
            print("3. Export to JSON")
            print("4. Export Analysis Report (TXT)")
            print("5. Export HTML Report")
            print("6. Export Complete Analysis (All Formats)")
            print("0. Back to Main Menu")
            print("-" * 60)
            
            choice = input("\nEnter your choice: ").strip()
            
            if choice == '0':
                break
            elif choice == '1':
                self.export_csv()
            elif choice == '2':
                self.export_excel()
            elif choice == '3':
                self.export_json()
            elif choice == '4':
                self.export_report()
            elif choice == '5':
                self.export_html()
            elif choice == '6':
                self.export_complete()
            else:
                print("Invalid choice!")
            
            input("\nPress Enter to continue...")
    
    def advanced_menu(self):
        """Submenu for advanced analysis"""
        while True:
            self.clear_screen()
            self.print_header()
            print("ADVANCED ANALYSIS MENU")
            print("-" * 60)
            print("1. Convert Data Types")
            print("2. Select Specific Columns")
            print("3. Merge with Another File")
            print("4. Time Series Analysis")
            print("5. View Column Details")
            print("0. Back to Main Menu")
            print("-" * 60)
            
            choice = input("\nEnter your choice: ").strip()
            
            if choice == '0':
                break
            elif choice == '1':
                self.convert_types()
            elif choice == '2':
                self.select_columns()
            elif choice == '3':
                self.merge_files()
            elif choice == '4':
                self.time_series_analysis()
            elif choice == '5':
                self.view_column_details()
            else:
                print("Invalid choice!")
            
            input("\nPress Enter to continue...")
    
    def check_data_loaded(self):
        """Check if data is loaded"""
        if self.df is None:
            print("\n⚠ No data loaded! Please load a CSV file first.")
            input("Press Enter to continue...")
            return False
        return True
    
    def load_file(self):
        """Load CSV file"""
        self.clear_screen()
        self.print_header()
        print("LOAD CSV FILE")
        print("-" * 60)
        file_path = input("Enter CSV file path: ").strip()
        
        if not file_path:
            print("❌ File path cannot be empty")
            return
        
        self.df = analyzer.load_csv(file_path)
        if self.df is not None:
            self.file_path = file_path
            print(f"\n✓ Successfully loaded: {file_path}")
            print(f"  Rows: {len(self.df)}, Columns: {len(self.df.columns)}")
        else:
            print("❌ Failed to load file")
    
    def view_summary(self):
        """View dataset summary"""
        if not self.check_data_loaded():
            return
        
        self.clear_screen()
        self.print_header()
        print("DATASET SUMMARY")
        print("-" * 60)
        
        summary = analyzer.get_summary(self.df)
        print(f"Rows: {summary['rows']}")
        print(f"Columns: {summary['columns']}")
        print(f"Memory Usage: {summary['memory_usage_mb']} MB")
        print(f"\nColumn Names: {', '.join(summary['column_names'])}")
        print(f"\nData Types:\n{summary['data_types']}")
        
        self.analysis_results['summary'] = summary
    
    def view_missing_values(self):
        """View missing values"""
        if not self.check_data_loaded():
            return
        
        self.clear_screen()
        self.print_header()
        print("MISSING VALUES")
        print("-" * 60)
        
        missing = analyzer.get_missing_values(self.df)
        if len(missing) == 0:
            print("✓ No missing values found!")
        else:
            print(missing)
        
        self.analysis_results['missing_values'] = missing
    
    def view_statistics(self):
        """View statistical summary"""
        if not self.check_data_loaded():
            return
        
        self.clear_screen()
        self.print_header()
        print("STATISTICAL SUMMARY")
        print("-" * 60)
        
        stats = analyzer.get_statistics(self.df)
        print(stats)
        
        self.analysis_results['statistics'] = stats
    
    def check_duplicates(self):
        """Check for duplicates"""
        if not self.check_data_loaded():
            return
        
        self.clear_screen()
        self.print_header()
        print("DUPLICATE ROWS")
        print("-" * 60)
        
        duplicates = analyzer.get_duplicates(self.df)
        print(f"Number of duplicate rows: {duplicates['count']}")
        
        if duplicates['count'] > 0:
            show = input("\nShow duplicate rows? (y/n): ").strip().lower()
            if show == 'y':
                print("\n", duplicates['rows'])
        
        self.analysis_results['duplicates'] = duplicates['count']
    
    def view_unique_values(self):
        """View unique values"""
        if not self.check_data_loaded():
            return
        
        self.clear_screen()
        self.print_header()
        print("UNIQUE VALUES PER COLUMN")
        print("-" * 60)
        
        unique = analyzer.get_unique_values(self.df)
        print(unique)
        
        self.analysis_results['unique_values'] = unique
    
    def detect_outliers_menu(self):
        """Detect outliers"""
        if not self.check_data_loaded():
            return
        
        self.clear_screen()
        self.print_header()
        print("OUTLIER DETECTION")
        print("-" * 60)
        
        numerical_cols = self.df.select_dtypes(include=['number']).columns.tolist()
        if not numerical_cols:
            print("No numerical columns found!")
            return
        
        print("Numerical columns:", ", ".join(numerical_cols))
        column = input("\nEnter column name: ").strip()
        
        if column not in self.df.columns:
            print("❌ Column not found!")
            return
        
        print("Methods: 1) IQR  2) Z-Score")
        method_choice = input("Choose method (1/2): ").strip()
        method = 'iqr' if method_choice == '1' else 'zscore'
        
        result = analyzer.detect_outliers(self.df, column, method)
        if result:
            print(f"\n✓ Outliers found: {result['count']} ({result['percentage']:.2f}%)")
            show = input("\nShow outlier rows? (y/n): ").strip().lower()
            if show == 'y':
                print("\n", result['outliers'])
    
    def view_correlation(self):
        """View correlation matrix"""
        if not self.check_data_loaded():
            return
        
        self.clear_screen()
        self.print_header()
        print("CORRELATION MATRIX")
        print("-" * 60)
        
        corr = analyzer.get_correlation_matrix(self.df)
        if corr is not None:
            print(corr)
            self.analysis_results['correlation'] = corr
        else:
            print("❌ Unable to calculate correlation")
    
    def filter_data_menu(self):
        """Filter data"""
        if not self.check_data_loaded():
            return
        
        self.clear_screen()
        self.print_header()
        print("FILTER DATA")
        print("-" * 60)
        
        print("Columns:", ", ".join(self.df.columns.tolist()))
        column = input("\nEnter column name: ").strip()
        
        if column not in self.df.columns:
            print("❌ Column not found!")
            return
        
        print("\nOperators: ==, !=, >, <, >=, <=")
        operator = input("Enter operator: ").strip()
        value = input("Enter value: ").strip()
        
        # Try to convert to number if possible
        try:
            value = float(value)
        except:
            pass
        
        filters = {column: (operator, value)}
        filtered_df = analyzer.filter_data(self.df, filters)
        
        print(f"\n✓ Filtered: {len(filtered_df)} rows (from {len(self.df)})")
        
        replace = input("\nReplace current data with filtered data? (y/n): ").strip().lower()
        if replace == 'y':
            self.df = filtered_df
            print("✓ Data replaced")
    
    def sort_data_menu(self):
        """Sort data"""
        if not self.check_data_loaded():
            return
        
        self.clear_screen()
        self.print_header()
        print("SORT DATA")
        print("-" * 60)
        
        print("Columns:", ", ".join(self.df.columns.tolist()))
        column = input("\nEnter column name to sort by: ").strip()
        
        if column not in self.df.columns:
            print("❌ Column not found!")
            return
        
        order = input("Ascending? (y/n): ").strip().lower()
        ascending = order == 'y'
        
        self.df = analyzer.sort_data(self.df, column, ascending)
        print("✓ Data sorted")
    
    def group_data_menu(self):
        """Group data"""
        if not self.check_data_loaded():
            return
        
        self.clear_screen()
        self.print_header()
        print("GROUP DATA")
        print("-" * 60)
        
        print("Columns:", ", ".join(self.df.columns.tolist()))
        group_col = input("\nEnter column to group by: ").strip()
        
        if group_col not in self.df.columns:
            print("❌ Column not found!")
            return
        
        agg_col = input("Enter column to aggregate: ").strip()
        if agg_col not in self.df.columns:
            print("❌ Column not found!")
            return
        
        print("\nAggregation functions: mean, sum, count, min, max")
        agg_func = input("Enter aggregation function: ").strip()
        
        grouped = analyzer.group_data(self.df, group_col, {agg_col: agg_func})
        if grouped is not None:
            print("\n", grouped)
    
    def clean_data_menu(self):
        """Clean data"""
        if not self.check_data_loaded():
            return
        
        self.clear_screen()
        self.print_header()
        print("CLEAN DATA (Handle Missing Values)")
        print("-" * 60)
        print("1. Drop rows with missing values")
        print("2. Forward fill")
        print("3. Backward fill")
        print("4. Simple imputation (mean/median/mode)")
        print("5. KNN imputation")
        print("0. Cancel")
        print("-" * 60)
        
        choice = input("\nEnter your choice: ").strip()
        
        method_map = {
            '1': 'drop',
            '2': 'forward_fill',
            '3': 'backward_fill',
            '4': 'simple',
            '5': 'knn'
        }
        
        if choice == '0':
            return
        
        if choice not in method_map:
            print("Invalid choice!")
            return
        
        method = method_map[choice]
        strategy = 'mean'
        
        if method == 'simple':
            print("\nStrategy: 1) mean  2) median  3) mode")
            strat_choice = input("Choose strategy: ").strip()
            strategy_map = {'1': 'mean', '2': 'median', '3': 'mode'}
            strategy = strategy_map.get(strat_choice, 'mean')
        
        cleaned_df = analyzer.clean_data(self.df, method, strategy)
        print(f"\n✓ Cleaned: {len(cleaned_df)} rows (removed {len(self.df) - len(cleaned_df)})")
        
        replace = input("\nReplace current data with cleaned data? (y/n): ").strip().lower()
        if replace == 'y':
            self.df = cleaned_df
            print("✓ Data replaced")
    
    # Visualization methods
    def plot_histogram(self):
        if not self.check_data_loaded():
            return
        
        numerical_cols = self.df.select_dtypes(include=['number']).columns.tolist()
        if not numerical_cols:
            print("No numerical columns!")
            return
        
        print("Numerical columns:", ", ".join(numerical_cols))
        column = input("\nEnter column name: ").strip()
        
        output_file = input("Save to file? (Enter filename or leave blank to display): ").strip()
        output_file = output_file if output_file else None
        
        if visualizer.plot_histogram(self.df, column, output_file=output_file):
            print("✓ Histogram created")
    
    def plot_correlation_heatmap(self):
        if not self.check_data_loaded():
            return
        
        output_file = input("Save to file? (Enter filename or leave blank to display): ").strip()
        output_file = output_file if output_file else None
        
        if visualizer.plot_correlation_heatmap(self.df, output_file=output_file):
            print("✓ Correlation heatmap created")
    
    def plot_box_plot(self):
        if not self.check_data_loaded():
            return
        
        numerical_cols = self.df.select_dtypes(include=['number']).columns.tolist()
        if not numerical_cols:
            print("No numerical columns!")
            return
        
        print("Numerical columns:", ", ".join(numerical_cols))
        column = input("\nEnter column name: ").strip()
        
        output_file = input("Save to file? (Enter filename or leave blank to display): ").strip()
        output_file = output_file if output_file else None
        
        if visualizer.plot_box_plot(self.df, column, output_file=output_file):
            print("✓ Box plot created")
    
    def plot_all_histograms(self):
        if not self.check_data_loaded():
            return
        
        output_dir = input("Enter output directory (default: visualizations): ").strip()
        output_dir = output_dir if output_dir else 'visualizations'
        
        if visualizer.plot_all_histograms(self.df, output_dir):
            print(f"✓ All histograms saved to {output_dir}")
    
    def plot_all_box_plots(self):
        if not self.check_data_loaded():
            return
        
        output_dir = input("Enter output directory (default: visualizations): ").strip()
        output_dir = output_dir if output_dir else 'visualizations'
        
        if visualizer.plot_all_box_plots(self.df, output_dir):
            print(f"✓ All box plots saved to {output_dir}")
    
    def plot_missing_values(self):
        if not self.check_data_loaded():
            return
        
        output_file = input("Save to file? (Enter filename or leave blank to display): ").strip()
        output_file = output_file if output_file else None
        
        if visualizer.plot_missing_values(self.df, output_file=output_file):
            print("✓ Missing values plot created")
    
    def create_dashboard(self):
        if not self.check_data_loaded():
            return
        
        output_dir = input("Enter output directory (default: visualizations): ").strip()
        output_dir = output_dir if output_dir else 'visualizations'
        
        print("\nCreating complete visualization dashboard...")
        if visualizer.create_visualization_dashboard(self.df, output_dir):
            print(f"✓ Dashboard created in {output_dir}")
    
    # Export methods
    def export_csv(self):
        if not self.check_data_loaded():
            return
        
        filename = input("Enter filename (default: output.csv): ").strip()
        filename = filename if filename else 'output.csv'
        
        if exporter.export_to_csv(self.df, filename):
            print(f"✓ Exported to {filename}")
    
    def export_excel(self):
        if not self.check_data_loaded():
            return
        
        filename = input("Enter filename (default: output.xlsx): ").strip()
        filename = filename if filename else 'output.xlsx'
        
        if exporter.export_to_excel(self.df, filename):
            print(f"✓ Exported to {filename}")
    
    def export_json(self):
        if not self.check_data_loaded():
            return
        
        filename = input("Enter filename (default: output.json): ").strip()
        filename = filename if filename else 'output.json'
        
        if exporter.export_to_json(self.df, filename):
            print(f"✓ Exported to {filename}")
    
    def export_report(self):
        if not self.check_data_loaded():
            return
        
        filename = input("Enter filename (default: analysis_report.txt): ").strip()
        filename = filename if filename else 'analysis_report.txt'
        
        if exporter.export_analysis_report(self.analysis_results, filename):
            print(f"✓ Report exported to {filename}")
    
    def export_html(self):
        if not self.check_data_loaded():
            return
        
        filename = input("Enter filename (default: report.html): ").strip()
        filename = filename if filename else 'report.html'
        
        if exporter.export_to_html(self.df, self.analysis_results, filename):
            print(f"✓ HTML report exported to {filename}")
    
    def export_complete(self):
        if not self.check_data_loaded():
            return
        
        output_dir = input("Enter output directory (default: exports): ").strip()
        output_dir = output_dir if output_dir else 'exports'
        
        print("\nExporting complete analysis...")
        if exporter.export_complete_analysis(self.df, self.analysis_results, output_dir):
            print(f"✓ Complete analysis exported to {output_dir}")
    
    # Advanced menu methods
    def convert_types(self):
        if not self.check_data_loaded():
            return
        
        print("Columns and current types:")
        for col in self.df.columns:
            print(f"  {col}: {self.df[col].dtype}")
        
        column = input("\nEnter column name: ").strip()
        if column not in self.df.columns:
            print("❌ Column not found!")
            return
        
        print("\nTarget types: int64, float64, str, bool, datetime64")
        target_type = input("Enter target type: ").strip()
        
        self.df = analyzer.convert_data_types(self.df, {column: target_type})
        print("✓ Data type converted")
    
    def select_columns(self):
        if not self.check_data_loaded():
            return
        
        print("Available columns:", ", ".join(self.df.columns.tolist()))
        columns_str = input("\nEnter column names (comma-separated): ").strip()
        columns = [col.strip() for col in columns_str.split(',')]
        
        self.df = analyzer.select_columns(self.df, columns)
        print(f"✓ Selected {len(self.df.columns)} columns")
    
    def merge_files(self):
        if not self.check_data_loaded():
            return
        
        file_path = input("Enter path to second CSV file: ").strip()
        df2 = analyzer.load_csv(file_path)
        
        if df2 is None:
            print("❌ Failed to load second file")
            return
        
        on_column = input("Enter column to merge on (or leave blank for index): ").strip()
        on_column = on_column if on_column else None
        
        print("\nMerge type: 1) inner  2) outer  3) left  4) right")
        choice = input("Choose merge type: ").strip()
        how_map = {'1': 'inner', '2': 'outer', '3': 'left', '4': 'right'}
        how = how_map.get(choice, 'inner')
        
        merged = analyzer.merge_dataframes(self.df, df2, on=on_column, how=how)
        if merged is not None:
            self.df = merged
            print(f"✓ Merged: {len(self.df)} rows")
    
    def time_series_analysis(self):
        if not self.check_data_loaded():
            return
        
        print("Columns:", ", ".join(self.df.columns.tolist()))
        date_col = input("\nEnter date column: ").strip()
        value_col = input("Enter value column: ").strip()
        
        result = analyzer.time_series_analysis(self.df, date_col, value_col)
        if result:
            print("\nTime Series Analysis:")
            for key, value in result.items():
                print(f"  {key}: {value}")
    
    def view_column_details(self):
        if not self.check_data_loaded():
            return
        
        print("Columns:", ", ".join(self.df.columns.tolist()))
        column = input("\nEnter column name: ").strip()
        
        info = analyzer.get_column_info(self.df, column)
        print("\nColumn Information:")
        for key, value in info.items():
            print(f"\n{key}:")
            print(value)
    
    def run(self):
        """Main application loop"""
        while True:
            self.clear_screen()
            self.print_menu()
            
            choice = input("\nEnter your choice: ").strip()
            
            if choice == '0':
                print("\nThank you for using CSV Analyzer!")
                sys.exit(0)
            elif choice == '1':
                self.load_file()
            elif choice == '2':
                self.view_summary()
            elif choice == '3':
                self.view_missing_values()
            elif choice == '4':
                self.view_statistics()
            elif choice == '5':
                self.check_duplicates()
            elif choice == '6':
                self.view_unique_values()
            elif choice == '7':
                self.detect_outliers_menu()
            elif choice == '8':
                self.view_correlation()
            elif choice == '9':
                self.filter_data_menu()
            elif choice == '10':
                self.sort_data_menu()
            elif choice == '11':
                self.group_data_menu()
            elif choice == '12':
                self.clean_data_menu()
            elif choice == '13':
                self.visualizations_menu()
            elif choice == '14':
                self.export_menu()
            elif choice == '15':
                self.advanced_menu()
            else:
                print("\n❌ Invalid choice! Please try again.")
            
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    menu = CSVAnalyzerMenu()
    menu.run()
