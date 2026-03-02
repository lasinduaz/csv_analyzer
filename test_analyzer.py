"""
Unit tests for CSV Analyzer
Run with: pytest test_analyzer.py -v
"""
import pytest
import pandas as pd
import numpy as np
from pathlib import Path
import tempfile
import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import analyzer
import exporter
import config_manager


class TestAnalyzer:
    """Test cases for analyzer module"""
    
    @pytest.fixture
    def sample_df(self):
        """Create a sample DataFrame for testing"""
        return pd.DataFrame({
            'A': [1, 2, 3, 4, 5, np.nan],
            'B': [10, 20, 30, 40, 50, 60],
            'C': ['a', 'b', 'c', 'd', 'e', 'f'],
            'D': [1.1, 2.2, 3.3, 4.4, 5.5, 6.6]
        })
    
    @pytest.fixture
    def sample_csv_file(self, sample_df):
        """Create a temporary CSV file for testing"""
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.csv') as f:
            sample_df.to_csv(f.name, index=False)
            yield f.name
        # Cleanup
        if os.path.exists(f.name):
            os.remove(f.name)
    
    def test_load_csv_success(self, sample_csv_file):
        """Test successful CSV loading"""
        df = analyzer.load_csv(sample_csv_file)
        assert df is not None
        assert len(df) == 6
        assert len(df.columns) == 4
    
    def test_load_csv_file_not_found(self):
        """Test loading non-existent file"""
        df = analyzer.load_csv('nonexistent_file.csv')
        assert df is None
    
    def test_get_summary(self, sample_df):
        """Test get_summary function"""
        summary = analyzer.get_summary(sample_df)
        assert summary['rows'] == 6
        assert summary['columns'] == 4
        assert 'A' in summary['column_names']
        assert 'memory_usage_mb' in summary
    
    def test_get_missing_values(self, sample_df):
        """Test missing values detection"""
        missing = analyzer.get_missing_values(sample_df)
        assert 'A' in missing.index
        assert missing.loc['A', 'Missing_Count'] == 1
    
    def test_get_statistics(self, sample_df):
        """Test statistical summary"""
        stats = analyzer.get_statistics(sample_df)
        assert stats is not None
        assert 'A' in stats.columns
    
    def test_get_duplicates(self, sample_df):
        """Test duplicate detection"""
        # Add a duplicate row
        df_with_dup = pd.concat([sample_df, sample_df.iloc[[0]]], ignore_index=True)
        result = analyzer.get_duplicates(df_with_dup)
        assert result['count'] == 1
    
    def test_get_unique_values(self, sample_df):
        """Test unique values count"""
        unique = analyzer.get_unique_values(sample_df)
        assert unique['C'] == 6
    
    def test_get_correlation_matrix(self, sample_df):
        """Test correlation matrix calculation"""
        corr = analyzer.get_correlation_matrix(sample_df)
        assert corr is not None
        assert 'A' in corr.columns
        assert 'B' in corr.columns
    
    def test_detect_outliers_iqr(self, sample_df):
        """Test outlier detection with IQR method"""
        result = analyzer.detect_outliers(sample_df, 'B', method='iqr')
        assert result is not None
        assert 'count' in result
        assert 'percentage' in result
    
    def test_detect_outliers_zscore(self, sample_df):
        """Test outlier detection with Z-score method"""
        result = analyzer.detect_outliers(sample_df, 'B', method='zscore')
        assert result is not None
    
    def test_detect_outliers_invalid_column(self, sample_df):
        """Test outlier detection with invalid column"""
        result = analyzer.detect_outliers(sample_df, 'nonexistent', method='iqr')
        assert result is None
    
    def test_clean_data_drop(self, sample_df):
        """Test data cleaning with drop method"""
        cleaned = analyzer.clean_data(sample_df, method='drop')
        assert len(cleaned) == 5  # One row with NaN should be dropped
    
    def test_clean_data_simple_imputation(self, sample_df):
        """Test data cleaning with simple imputation"""
        cleaned = analyzer.clean_data(sample_df, method='simple', strategy='mean')
        assert len(cleaned) == 6
        assert not cleaned['A'].isnull().any()
    
    def test_filter_data(self, sample_df):
        """Test data filtering"""
        filtered = analyzer.filter_data(sample_df, {'B': ('>', 25)})
        assert len(filtered) == 4
    
    def test_sort_data(self, sample_df):
        """Test data sorting"""
        sorted_df = analyzer.sort_data(sample_df, 'B', ascending=False)
        assert sorted_df['B'].iloc[0] == 60
    
    def test_group_data(self, sample_df):
        """Test data grouping"""
        # Add a grouping column
        sample_df['Group'] = ['X', 'X', 'Y', 'Y', 'Z', 'Z']
        grouped = analyzer.group_data(sample_df, 'Group', {'B': 'mean'})
        assert grouped is not None
        assert len(grouped) == 3
    
    def test_select_columns(self, sample_df):
        """Test column selection"""
        selected = analyzer.select_columns(sample_df, ['A', 'B'])
        assert len(selected.columns) == 2
        assert 'A' in selected.columns
        assert 'B' in selected.columns
    
    def test_convert_data_types(self, sample_df):
        """Test data type conversion"""
        converted = analyzer.convert_data_types(sample_df, {'B': 'float64'})
        assert converted['B'].dtype == 'float64'
    
    def test_get_column_info(self, sample_df):
        """Test column info retrieval"""
        info = analyzer.get_column_info(sample_df, 'A')
        assert info['name'] == 'A'
        assert 'dtype' in info
        assert 'null_count' in info
    
    def test_merge_dataframes(self, sample_df):
        """Test DataFrame merging"""
        df2 = pd.DataFrame({
            'C': ['a', 'b', 'c'],
            'E': [100, 200, 300]
        })
        merged = analyzer.merge_dataframes(sample_df, df2, on='C', how='inner')
        assert merged is not None
        assert 'E' in merged.columns


class TestExporter:
    """Test cases for exporter module"""
    
    @pytest.fixture
    def sample_df(self):
        """Create a sample DataFrame for testing"""
        return pd.DataFrame({
            'A': [1, 2, 3],
            'B': [10, 20, 30],
            'C': ['x', 'y', 'z']
        })
    
    @pytest.fixture
    def temp_dir(self):
        """Create temporary directory for exports"""
        with tempfile.TemporaryDirectory() as tmpdir:
            yield tmpdir
    
    def test_export_to_csv(self, sample_df, temp_dir):
        """Test CSV export"""
        output_file = os.path.join(temp_dir, 'test.csv')
        result = exporter.export_to_csv(sample_df, output_file)
        assert result is True
        assert os.path.exists(output_file)
    
    def test_export_to_excel(self, sample_df, temp_dir):
        """Test Excel export"""
        output_file = os.path.join(temp_dir, 'test.xlsx')
        result = exporter.export_to_excel(sample_df, output_file)
        assert result is True
        assert os.path.exists(output_file)
    
    def test_export_to_json(self, sample_df, temp_dir):
        """Test JSON export"""
        output_file = os.path.join(temp_dir, 'test.json')
        result = exporter.export_to_json(sample_df, output_file)
        assert result is True
        assert os.path.exists(output_file)
    
    def test_export_analysis_report(self, temp_dir):
        """Test analysis report export"""
        output_file = os.path.join(temp_dir, 'report.txt')
        analysis_data = {'summary': 'test', 'stats': 'data'}
        result = exporter.export_analysis_report(analysis_data, output_file)
        assert result is True
        assert os.path.exists(output_file)
    
    def test_export_to_html(self, sample_df, temp_dir):
        """Test HTML export"""
        output_file = os.path.join(temp_dir, 'report.html')
        analysis_data = {'test': 'data'}
        result = exporter.export_to_html(sample_df, analysis_data, output_file)
        assert result is True
        assert os.path.exists(output_file)


class TestConfigManager:
    """Test cases for config manager"""
    
    @pytest.fixture
    def temp_config_file(self):
        """Create temporary config file"""
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.yaml') as f:
            yield f.name
        # Cleanup
        if os.path.exists(f.name):
            os.remove(f.name)
    
    def test_config_creation(self, temp_config_file):
        """Test config creation"""
        config = config_manager.Config(temp_config_file)
        assert config is not None
    
    def test_config_get(self, temp_config_file):
        """Test getting config values"""
        config = config_manager.Config(temp_config_file)
        value = config.get('general', 'default_output_dir')
        assert value is not None
    
    def test_config_set(self, temp_config_file):
        """Test setting config values"""
        config = config_manager.Config(temp_config_file)
        config.set('general', 'test_key', 'test_value')
        assert config.get('general', 'test_key') == 'test_value'
    
    def test_config_save_load(self, temp_config_file):
        """Test saving and loading config"""
        config = config_manager.Config(temp_config_file)
        config.set('general', 'test_key', 'test_value')
        config.save_config()
        
        # Load config again
        config2 = config_manager.Config(temp_config_file)
        assert config2.get('general', 'test_key') == 'test_value'
    
    def test_config_reset(self, temp_config_file):
        """Test resetting config to defaults"""
        config = config_manager.Config(temp_config_file)
        config.set('general', 'test_key', 'test_value')
        config.reset_to_defaults()
        assert config.get('general', 'test_key') is None


# Run tests
if __name__ == "__main__":
    pytest.main([__file__, '-v'])
