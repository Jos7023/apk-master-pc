import os
import subprocess
import shutil
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from ..utils.logger import logger
from ..utils.file_utils import FileUtils

class APKHandler:
    def __init__(self, apktool_path: str = "apktool"):
        self.apktool_path = apktool_path
        self.temp_dir = "temp_apk_processing"
        FileUtils.ensure_directory(self.temp_dir)
        logger.info("APKHandler initialized")
    
    def check_dependencies(self) -> Dict[str, bool]:
        """Check if required tools are available"""
        dependencies = {
            'apktool': False,
            'java': False,
            'aapt': False
        }
        
        try:
            # Check apktool
            result = subprocess.run([self.apktool_path, '--version'], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                dependencies['apktool'] = True
                logger.info(f"Apktool found: {result.stdout.strip()}")
        except Exception as e:
            logger.warning(f"Apktool not found: {e}")
        
        # Check Java
        try:
            result = subprocess.run(['java', '-version'], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                dependencies['java'] = True
                logger.info("Java found")
        except Exception as e:
            logger.warning(f"Java not found: {e}")
        
        return dependencies
    
    def decompile_apk(self, apk_path: str, output_dir: str = None) -> Tuple[bool, str]:
        """Decompile APK using apktool"""
        if not os.path.exists(apk_path):
            logger.error(f"APK file not found: {apk_path}")
            return False, f"APK file not found: {apk_path}"
        
        if output_dir is None:
            apk_name = Path(apk_path).stem
            output_dir = os.path.join(self.temp_dir, f"decompiled_{apk_name}")
        
        try:
            logger.info(f"Decompiling {apk_path} to {output_dir}")
            
            # Clean output directory if it exists
            if os.path.exists(output_dir):
                FileUtils.safe_delete(output_dir)
            
            # Run apktool decompile command
            cmd = [
                self.apktool_path,
                'd',
                apk_path,
                '-o',
                output_dir,
                '-f'
            ]
            
            logger.debug(f"Running command: {' '.join(cmd)}")
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                logger.info(f"Successfully decompiled APK to {output_dir}")
                return True, output_dir
            else:
                error_msg = f"Apktool error: {result.stderr}"
                logger.error(error_msg)
                return False, error_msg
                
        except Exception as e:
            error_msg = f"Decompilation failed: {e}"
            logger.error(error_msg)
            return False, error_msg
    
    def analyze_apk_structure(self, decompiled_dir: str) -> Dict:
        """Analyze decompiled APK structure"""
        if not os.path.exists(decompiled_dir):
            return {"error": "Decompiled directory not found"}
        
        structure = {
            "smali_dirs": [],
            "resource_dirs": [],
            "manifest_file": "",
            "assets_dirs": [],
            "lib_dirs": [],
            "total_files": 0
        }
        
        try:
            for root, dirs, files in os.walk(decompiled_dir):
                relative_path = os.path.relpath(root, decompiled_dir)
                
                # Count smali directories
                if 'smali' in root and not 'smali_classes' in root:
                    structure["smali_dirs"].append(relative_path)
                
                # Find resources
                if 'res' in root and relative_path == 'res':
                    structure["resource_dirs"].append(relative_path)
                
                # Find assets
                if 'assets' in root and relative_path == 'assets':
                    structure["assets_dirs"].append(relative_path)
                
                # Find libs
                if 'lib' in root and relative_path == 'lib':
                    structure["lib_dirs"].append(relative_path)
                
                # Find AndroidManifest.xml
                if 'AndroidManifest.xml' in files and relative_path == '.':
                    structure["manifest_file"] = os.path.join(root, 'AndroidManifest.xml')
                
                structure["total_files"] += len(files)
            
            logger.info(f"APK structure analyzed: {len(structure['smali_dirs'])} smali dirs, "
                       f"{structure['total_files']} total files")
            
        except Exception as e:
            logger.error(f"Error analyzing APK structure: {e}")
        
        return structure
    
    def recompile_apk(self, decompiled_dir: str, output_apk_path: str) -> Tuple[bool, str]:
        """Recompile decompiled APK"""
        if not os.path.exists(decompiled_dir):
            return False, "Decompiled directory not found"
        
        try:
            logger.info(f"Recompiling {decompiled_dir} to {output_apk_path}")
            
            cmd = [
                self.apktool_path,
                'b',
                decompiled_dir,
                '-o',
                output_apk_path
            ]
            
            logger.debug(f"Running command: {' '.join(cmd)}")
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                logger.info(f"Successfully recompiled APK to {output_apk_path}")
                return True, output_apk_path
            else:
                error_msg = f"Recompilation failed: {result.stderr}"
                logger.error(error_msg)
                return False, error_msg
                
        except Exception as e:
            error_msg = f"Recompilation failed: {e}"
            logger.error(error_msg)
            return False, error_msg
    
    def cleanup(self):
        """Clean up temporary files"""
        if os.path.exists(self.temp_dir):
            FileUtils.safe_delete(self.temp_dir)
            logger.info("Temporary files cleaned up")