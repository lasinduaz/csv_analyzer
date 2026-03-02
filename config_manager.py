"""
Configuration manager for CSV Analyzer
Handles loading and saving configuration settings
"""
import yaml
import json
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


class Config:
    """Configuration manager class"""
    
    DEFAULT_CONFIG = {
        'general': {
            'default_output_dir': 'exports',
            'default_visualization_dir': 'visualizations',
            'auto_save_logs': True,
            'log_level': 'INFO'
        },
        'data_loading': {
            'encoding': 'utf-8',
            'delimiter': ',',
            'skip_rows': 0,
            'max_rows': None
        },
        'cleaning': {
            'default_method': 'drop',
            'imputation_strategy': 'mean',
            'remove_duplicates': False
        },
        'analysis': {
            'outlier_method': 'iqr',
            'correlation_threshold': 0.7,
            'statistical_significance': 0.05
        },
        'visualization': {
            'style': 'whitegrid',
            'figure_size': [12, 8],
            'dpi': 300,
            'color_palette': 'Set2',
            'save_format': 'png'
        },
        'export': {
            'default_format': 'csv',
            'excel_engine': 'xlsxwriter',
            'json_orient': 'records',
            'include_index': False
        }
    }
    
    def __init__(self, config_file='config.yaml'):
        """
        Initialize configuration manager
        
        Args:
            config_file: path to configuration file
        """
        self.config_file = config_file
        self.config = self.DEFAULT_CONFIG.copy()
        self.load_config()
    
    def load_config(self):
        """Load configuration from file"""
        try:
            if Path(self.config_file).exists():
                with open(self.config_file, 'r') as f:
                    if self.config_file.endswith('.yaml') or self.config_file.endswith('.yml'):
                        loaded_config = yaml.safe_load(f)
                    elif self.config_file.endswith('.json'):
                        loaded_config = json.load(f)
                    else:
                        logger.error("Unsupported config file format")
                        return False
                
                # Update default config with loaded values
                if loaded_config:
                    self._update_config(self.config, loaded_config)
                
                logger.info(f"Configuration loaded from {self.config_file}")
                return True
            else:
                logger.info("No config file found, using defaults")
                # Create default config file
                self.save_config()
                return True
        except Exception as e:
            logger.error(f"Error loading configuration: {e}")
            return False
    
    def save_config(self):
        """Save configuration to file"""
        try:
            with open(self.config_file, 'w') as f:
                if self.config_file.endswith('.yaml') or self.config_file.endswith('.yml'):
                    yaml.dump(self.config, f, default_flow_style=False, indent=2)
                elif self.config_file.endswith('.json'):
                    json.dump(self.config, f, indent=2)
                else:
                    logger.error("Unsupported config file format")
                    return False
            
            logger.info(f"Configuration saved to {self.config_file}")
            return True
        except Exception as e:
            logger.error(f"Error saving configuration: {e}")
            return False
    
    def _update_config(self, base, updates):
        """Recursively update configuration dictionary"""
        for key, value in updates.items():
            if isinstance(value, dict) and key in base:
                self._update_config(base[key], value)
            else:
                base[key] = value
    
    def get(self, section, key=None, default=None):
        """
        Get configuration value
        
        Args:
            section: configuration section
            key: configuration key (optional)
            default: default value if key not found
        """
        try:
            if key is None:
                return self.config.get(section, default)
            return self.config.get(section, {}).get(key, default)
        except Exception as e:
            logger.error(f"Error getting config value: {e}")
            return default
    
    def set(self, section, key, value):
        """
        Set configuration value
        
        Args:
            section: configuration section
            key: configuration key
            value: value to set
        """
        try:
            if section not in self.config:
                self.config[section] = {}
            self.config[section][key] = value
            logger.debug(f"Config updated: {section}.{key} = {value}")
            return True
        except Exception as e:
            logger.error(f"Error setting config value: {e}")
            return False
    
    def reset_to_defaults(self):
        """Reset configuration to defaults"""
        self.config = self.DEFAULT_CONFIG.copy()
        logger.info("Configuration reset to defaults")
        return self.save_config()
    
    def get_all(self):
        """Get all configuration"""
        return self.config.copy()
    
    def print_config(self):
        """Print current configuration"""
        print("\n" + "=" * 60)
        print("CURRENT CONFIGURATION")
        print("=" * 60)
        self._print_dict(self.config)
        print("=" * 60 + "\n")
    
    def _print_dict(self, d, indent=0):
        """Helper to print nested dictionary"""
        for key, value in d.items():
            if isinstance(value, dict):
                print("  " * indent + f"{key}:")
                self._print_dict(value, indent + 1)
            else:
                print("  " * indent + f"{key}: {value}")


# Global configuration instance
_config_instance = None


def get_config(config_file='config.yaml'):
    """
    Get global configuration instance (singleton)
    
    Args:
        config_file: path to configuration file
    """
    global _config_instance
    if _config_instance is None:
        _config_instance = Config(config_file)
    return _config_instance


# Example usage
if __name__ == "__main__":
    # Create config instance
    config = Config('config.yaml')
    
    # Print current config
    config.print_config()
    
    # Get specific values
    print(f"Default output dir: {config.get('general', 'default_output_dir')}")
    print(f"DPI for plots: {config.get('visualization', 'dpi')}")
    
    # Set a value
    config.set('general', 'default_output_dir', 'my_exports')
    
    # Save config
    config.save_config()
    
    print("\nConfiguration saved!")
