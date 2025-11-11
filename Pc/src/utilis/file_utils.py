import os
import shutil
import tempfile
from pathlib import Path
from .logger import logger

class FileUtils:
    @staticmethod
    def ensure_directory(path):
        """Ensure directory exists, create if not"""
        Path(path).mkdir(parents=True, exist_ok=True)
        return path
    
    @staticmethod
    def safe_delete(path):
        """Safely delete file or directory"""
        try:
            if os.path.isfile(path):
                os.remove(path)
                logger.info(f"Deleted file: {path}")
            elif os.path.isdir(path):
                shutil.rmtree(path)
                logger.info(f"Deleted directory: {path}")
        except Exception as e:
            logger.error(f"Error deleting {path}: {e}")
    
    @staticmethod
    def copy_file(src, dst):
        """Copy file with logging"""
        try:
            shutil.copy2(src, dst)
            logger.info(f"Copied {src} to {dst}")
            return True
        except Exception as e:
            logger.error(f"Error copying {src} to {dst}: {e}")
            return False
    
    @staticmethod
    def get_temp_dir(prefix="apk_master_"):
        """Get temporary directory"""
        return tempfile.mkdtemp(prefix=prefix)
    
    @staticmethod
    def find_files(directory, pattern):
        """Find files matching pattern recursively"""
        return list(Path(directory).rglob(pattern))