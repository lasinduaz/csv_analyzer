import pandas as pd
import numpy as np
from scipy import stats
from sklearn.impute import SimpleImputer, KNNImputer
import logging

logger = logging.getLogger(__name__)


def load_csv(file, **kwargs):
    """
    Load CSV file with enhanced error handling and options
    
    Args:
        file: path to CSV file
        **kwargs: additional pandas read_csv parameters
    """
    try:
        df = pd.read_csv(file, **kwargs)
        logger.info(f"Successfully loaded {file}: {len(df)} rows, {len(df.columns)} columns")
        return df 
    except FileNotFoundError:
        logger.error(f"File '{file}' not found")
        return None
    except pd.errors.EmptyDataError:
        logger.error(f"File '{file}' is empty")
        return None
    except pd.errors.ParserError as e:
        logger.error(f"Error parsing CSV: {e}")
        return None
    except Exception as e:
        logger.error(f"Error reading CSV: {e}")
        return None


def load_multiple_files(file_paths):
    """
    Load and concatenate multiple CSV files
    
    Args:
        file_paths: list of file paths
    """
    try:
        dfs = []
        for file_path in file_paths:
            df = load_csv(file_path)
            if df is not None:
                dfs.append(df)
        
        if not dfs:
            logger.error("No valid files loaded")
            return None
        
        combined_df = pd.concat(dfs, ignore_index=True)
        logger.info(f"Combined {len(dfs)} files into one DataFrame")
        return combined_df
    except Exception as e:
        logger.error(f"Error loading multiple files: {e}")
        return None


def get_summary(df):
    """Get comprehensive dataset summary"""
    rows = df.shape[0]
    cols = df.shape[1]
    columns = df.columns.tolist()
    types = df.dtypes
    memory_usage = df.memory_usage(deep=True).sum() / 1024**2  # MB
    
    return {
        "rows": rows,
        "columns": cols,
        "column_names": columns,
        "data_types": types,
        "memory_usage_mb": f"{memory_usage:.2f}"
    }


def get_missing_values(df):
    """Get detailed missing value information"""
    missing_count = df.isnull().sum()
    missing_pct = (df.isnull().sum() / len(df)) * 100
    
    missing_df = pd.DataFrame({
        'Missing_Count': missing_count,
        'Missing_Percentage': missing_pct
    })
    
    return missing_df[missing_df['Missing_Count'] > 0].sort_values('Missing_Count', ascending=False)


def get_statistics(df):
    """Get comprehensive statistics for numerical columns"""
    return df.describe(include='all')


def get_duplicates(df):
    """Find and return duplicate rows"""
    duplicate_count = df.duplicated().sum()
    duplicate_rows = df[df.duplicated(keep=False)]
    return {
        'count': duplicate_count,
        'rows': duplicate_rows
    }


def get_unique_values(df):
    """Get unique value counts for each column"""
    unique_counts = df.nunique()
    return unique_counts


def get_correlation_matrix(df):
    """
    Calculate correlation matrix for numerical columns
    
    Args:
        df: pandas DataFrame
    """
    try:
        numerical_df = df.select_dtypes(include=[np.number])
        if numerical_df.empty:
            logger.warning("No numerical columns for correlation")
            return None
        
        corr_matrix = numerical_df.corr()
        return corr_matrix
    except Exception as e:
        logger.error(f"Error calculating correlation: {e}")
        return None


def detect_outliers(df, column, method='iqr'):
    """
    Detect outliers in a numerical column
    
    Args:
        df: pandas DataFrame
        column: column name
        method: 'iqr' or 'zscore'
    """
    try:
        if column not in df.columns:
            logger.error(f"Column '{column}' not found")
            return None
        
        if not pd.api.types.is_numeric_dtype(df[column]):
            logger.error(f"Column '{column}' is not numerical")
            return None
        
        data = df[column].dropna()
        
        if method == 'iqr':
            Q1 = data.quantile(0.25)
            Q3 = data.quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            outliers = df[(df[column] < lower_bound) | (df[column] > upper_bound)]
            
        elif method == 'zscore':
            z_scores = np.abs(stats.zscore(data))
            outlier_indices = np.where(z_scores > 3)[0]
            outliers = df.iloc[outlier_indices]
        
        else:
            logger.error(f"Unknown method: {method}")
            return None
        
        return {
            'count': len(outliers),
            'outliers': outliers,
            'percentage': (len(outliers) / len(df)) * 100
        }
    except Exception as e:
        logger.error(f"Error detecting outliers: {e}")
        return None


def convert_data_types(df, conversions):
    """
    Convert column data types
    
    Args:
        df: pandas DataFrame
        conversions: dict of {column: target_type}
    """
    try:
        df_copy = df.copy()
        for column, target_type in conversions.items():
            if column in df_copy.columns:
                df_copy[column] = df_copy[column].astype(target_type)
                logger.info(f"Converted {column} to {target_type}")
        return df_copy
    except Exception as e:
        logger.error(f"Error converting data types: {e}")
        return df


def filter_data(df, filters):
    """
    Filter DataFrame based on conditions
    
    Args:
        df: pandas DataFrame
        filters: dict of {column: value} or {column: (operator, value)}
    """
    try:
        df_filtered = df.copy()
        for column, condition in filters.items():
            if column not in df.columns:
                logger.warning(f"Column '{column}' not found, skipping")
                continue
            
            if isinstance(condition, tuple):
                operator, value = condition
                if operator == '>':
                    df_filtered = df_filtered[df_filtered[column] > value]
                elif operator == '<':
                    df_filtered = df_filtered[df_filtered[column] < value]
                elif operator == '>=':
                    df_filtered = df_filtered[df_filtered[column] >= value]
                elif operator == '<=':
                    df_filtered = df_filtered[df_filtered[column] <= value]
                elif operator == '==':
                    df_filtered = df_filtered[df_filtered[column] == value]
                elif operator == '!=':
                    df_filtered = df_filtered[df_filtered[column] != value]
            else:
                df_filtered = df_filtered[df_filtered[column] == condition]
        
        return df_filtered
    except Exception as e:
        logger.error(f"Error filtering data: {e}")
        return df


def sort_data(df, columns, ascending=True):
    """
    Sort DataFrame by columns
    
    Args:
        df: pandas DataFrame
        columns: column name or list of column names
        ascending: bool or list of bool
    """
    try:
        return df.sort_values(by=columns, ascending=ascending)
    except Exception as e:
        logger.error(f"Error sorting data: {e}")
        return df


def group_data(df, by_columns, agg_dict):
    """
    Group data and apply aggregations
    
    Args:
        df: pandas DataFrame
        by_columns: column(s) to group by
        agg_dict: dict of {column: aggregation_function}
    """
    try:
        grouped = df.groupby(by_columns).agg(agg_dict)
        return grouped
    except Exception as e:
        logger.error(f"Error grouping data: {e}")
        return None


def select_columns(df, columns):
    """
    Select specific columns from DataFrame
    
    Args:
        df: pandas DataFrame
        columns: list of column names
    """
    try:
        valid_columns = [col for col in columns if col in df.columns]
        if len(valid_columns) < len(columns):
            missing = set(columns) - set(valid_columns)
            logger.warning(f"Columns not found: {missing}")
        
        return df[valid_columns]
    except Exception as e:
        logger.error(f"Error selecting columns: {e}")
        return df


def clean_data(df, method='drop', strategy='mean'):
    """
    Clean data with multiple imputation strategies
    
    Args:
        df: pandas DataFrame
        method: 'drop', 'simple', 'knn', 'forward_fill', 'backward_fill'
        strategy: for simple imputation - 'mean', 'median', 'mode', 'constant'
    """
    try:
        if method == 'drop':
            return df.dropna()
        
        elif method == 'forward_fill':
            return df.fillna(method='ffill')
        
        elif method == 'backward_fill':
            return df.fillna(method='bfill')
        
        elif method == 'simple':
            df_copy = df.copy()
            numerical_cols = df_copy.select_dtypes(include=[np.number]).columns
            
            if strategy in ['mean', 'median']:
                imputer = SimpleImputer(strategy=strategy)
                df_copy[numerical_cols] = imputer.fit_transform(df_copy[numerical_cols])
            elif strategy == 'mode':
                for col in df_copy.columns:
                    df_copy[col].fillna(df_copy[col].mode()[0] if not df_copy[col].mode().empty else 0, inplace=True)
            
            return df_copy
        
        elif method == 'knn':
            df_copy = df.copy()
            numerical_cols = df_copy.select_dtypes(include=[np.number]).columns
            imputer = KNNImputer(n_neighbors=5)
            df_copy[numerical_cols] = imputer.fit_transform(df_copy[numerical_cols])
            return df_copy
        
        else:
            return df
            
    except Exception as e:
        logger.error(f"Error cleaning data: {e}")
        return df


def merge_dataframes(df1, df2, on=None, how='inner'):
    """
    Merge two DataFrames
    
    Args:
        df1: first DataFrame
        df2: second DataFrame
        on: column(s) to merge on
        how: 'inner', 'outer', 'left', 'right'
    """
    try:
        merged = pd.merge(df1, df2, on=on, how=how)
        logger.info(f"Merged DataFrames: {len(merged)} rows")
        return merged
    except Exception as e:
        logger.error(f"Error merging DataFrames: {e}")
        return None


def detect_time_series(df):
    """
    Detect and parse datetime columns
    
    Args:
        df: pandas DataFrame
    """
    try:
        df_copy = df.copy()
        datetime_columns = []
        
        for col in df_copy.columns:
            try:
                df_copy[col] = pd.to_datetime(df_copy[col])
                datetime_columns.append(col)
                logger.info(f"Detected datetime column: {col}")
            except:
                pass
        
        return df_copy, datetime_columns
    except Exception as e:
        logger.error(f"Error detecting time series: {e}")
        return df, []


def time_series_analysis(df, date_column, value_column):
    """
    Perform basic time series analysis
    
    Args:
        df: pandas DataFrame
        date_column: column with datetime values
        value_column: column with numerical values to analyze
    """
    try:
        df_copy = df.copy()
        df_copy[date_column] = pd.to_datetime(df_copy[date_column])
        df_copy = df_copy.sort_values(date_column)
        
        # Calculate statistics
        analysis = {
            'start_date': df_copy[date_column].min(),
            'end_date': df_copy[date_column].max(),
            'total_days': (df_copy[date_column].max() - df_copy[date_column].min()).days,
            'mean': df_copy[value_column].mean(),
            'trend': df_copy[value_column].diff().mean()  # Simple trend
        }
        
        return analysis
    except Exception as e:
        logger.error(f"Error in time series analysis: {e}")
        return None


def get_column_info(df, column):
    """Get detailed information for a specific column"""
    if column not in df.columns:
        return f"Column '{column}' not found"
    
    info = {
        'name': column,
        'dtype': df[column].dtype,
        'non_null_count': df[column].count(),
        'null_count': df[column].isnull().sum(),
        'unique_values': df[column].nunique(),
        'statistics': df[column].describe() if pd.api.types.is_numeric_dtype(df[column]) else None
    }
    
    return info


def export_analysis(analysis_data, filename='analysis_report.txt'):
    """Export analysis results to a file"""
    try:
        with open(filename, 'w') as f:
            f.write(str(analysis_data))
        logger.info(f"Analysis exported to {filename}")
        return True
    except Exception as e:
        logger.error(f"Error exporting analysis: {e}")
        return False