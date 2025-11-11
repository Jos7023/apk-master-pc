import unittest
import os
import tempfile
from pathlib import Path
from src.main.apk_handler import APKHandler
from src.utils.file_utils import FileUtils

class TestAPKHandler(unittest.TestCase):
    def setUp(self):
        self.apk_handler = APKHandler()
        self.test_dir = tempfile.mkdtemp()
        
    def tearDown(self):
        FileUtils.safe_delete(self.test_dir)
    
    def test_dependency_check(self):
        """Test dependency checking"""
        dependencies = self.apk_handler.check_dependencies()
        self.assertIsInstance(dependencies, dict)
        self.assertIn('apktool', dependencies)
        self.assertIn('java', dependencies)
        print("Dependencies check completed")
    
    def test_directory_creation(self):
        """Test directory utility functions"""
        test_path = os.path.join(self.test_dir, "test_subdir")
        result_path = FileUtils.ensure_directory(test_path)
        self.assertTrue(os.path.exists(result_path))
        print("Directory creation test passed")

if __name__ == '__main__':
    unittest.main()