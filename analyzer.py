import pandas as pd


def load_csv(file):

    try:
        # get import files
        df = pd.read_csv(file)
        return df 
    except FileNotFoundError:
        print(f"Error: File '{file}' not found")
        return None
    except Exception as e:
        print(f"Error reading CSV: {e}")
        return None
    
def get_summary(df):
     # return the coloum 
     rows = df.shape[0]
     cols = df.shape[1]
     columns = df.columns.tolist()
     types = df.dtypes
     return {
         "rows": rows,
         "columns": cols,
         "column_names": columns,
         "data_types": types
     }
def get_missing_values(df):
    
    # get missing values
    missing_values = df.isnull().sum()
    return missing_values

def get_statistics(df):
    
    # get statistics for numerical columns
    statistics = df.describe()
    return statistics

def get_duplicates(df):
    
    # find duplicate rows
    duplicate_count = df.duplicated().sum()
    return duplicate_count

def get_unique_values(df):
    
    # get unique value counts for each column
    unique_counts = df.nunique()
    return unique_counts

def clean_data(df, method='drop'):
    
    # clean data by handling missing values
    if method == 'drop':
        return df.dropna()
    elif method == 'fill':
        return df.fillna(df.mean(numeric_only=True))
    else:
        return df

def get_column_info(df, column):
    
    # get detailed info for a specific column
    if column not in df.columns:
        return f"Column '{column}' not found"
    return df[column].describe()

def export_analysis(analysis_data, filename='analysis_report.txt'):
    
    # export analysis results to a file
    try:
        with open(filename, 'w') as f:
            f.write(str(analysis_data))
        print(f"Analysis exported to {filename}")
        return True
    except Exception as e:
        print(f"Error exporting analysis: {e}")
        return False