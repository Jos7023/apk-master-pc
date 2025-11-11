import os
import re
from pathlib import Path
from typing import List, Dict, Tuple
from ..utils.logger import logger
from ..utils.file_utils import FileUtils

class SmaliModifier:
    def __init__(self):
        logger.info("SmaliModifier initialized")
    
    def find_smali_files(self, decompiled_dir: str, pattern: str = "**/*.smali") -> List[str]:
        """Find all smali files in decompiled directory"""
        smali_files = FileUtils.find_files(decompiled_dir, pattern)
        return [str(f) for f in smali_files]
    
    def search_in_smali(self, smali_file: str, search_pattern: str) -> List[Tuple[int, str]]:
        """Search for pattern in smali file"""
        matches = []
        try:
            with open(smali_file, 'r', encoding='utf-8') as file:
                for line_num, line in enumerate(file, 1):
                    if re.search(search_pattern, line, re.IGNORECASE):
                        matches.append((line_num, line.strip()))
            logger.debug(f"Found {len(matches)} matches in {smali_file}")
        except Exception as e:
            logger.error(f"Error searching in {smali_file}: {e}")
        return matches
    
    def modify_smali_method(self, smali_file: str, method_signature: str, 
                          new_implementation: str) -> Tuple[bool, str]:
        """Modify a specific method in smali file"""
        try:
            with open(smali_file, 'r', encoding='utf-8') as file:
                lines = file.readlines()
            
            in_target_method = False
            method_start = -1
            method_end = -1
            brace_count = 0
            
            # Find the method
            for i, line in enumerate(lines):
                if method_signature in line and '.method' in line:
                    in_target_method = True
                    method_start = i
                    brace_count = 0
                    logger.debug(f"Found method at line {i}")
                
                if in_target_method:
                    brace_count += line.count('{')
                    brace_count -= line.count('}')
                    
                    if brace_count == 0 and method_start != i:
                        method_end = i
                        break
            
            if method_start == -1:
                return False, f"Method {method_signature} not found"
            
            if method_end == -1:
                return False, "Could not determine method end"
            
            # Replace method implementation
            new_lines = lines[:method_start] + [new_implementation + '\n'] + lines[method_end:]
            
            # Backup original file
            backup_file = smali_file + '.bak'
            FileUtils.copy_file(smali_file, backup_file)
            
            # Write modified content
            with open(smali_file, 'w', encoding='utf-8') as file:
                file.writelines(new_lines)
            
            logger.info(f"Successfully modified method in {smali_file}")
            return True, f"Method modified successfully. Backup created at {backup_file}"
            
        except Exception as e:
            logger.error(f"Error modifying smali method: {e}")
            return False, f"Modification failed: {e}"
    
    def remove_ads_smali(self, decompiled_dir: str) -> Dict[str, List[str]]:
        """Basic ad removal pattern - this will be enhanced with AI later"""
        modifications = {
            'ad_networks_removed': [],
            'ad_methods_commented': [],
            'ad_classes_modified': []
        }
        
        try:
            smali_files = self.find_smali_files(decompiled_dir)
            ad_patterns = [
                r'admob|ads?|adview|banner',
                r'google\.ads|com\.google\.ads',
                r'facebook\.ads',
                r'unityads',
                r'adcolony'
            ]
            
            for smali_file in smali_files:
                for pattern in ad_patterns:
                    matches = self.search_in_smali(smali_file, pattern)
                    if matches:
                        modifications['ad_networks_removed'].append(smali_file)
                        logger.info(f"Found ad-related code in {smali_file}")
                        break
            
            logger.info(f"Ad removal analysis complete: {len(modifications['ad_networks_removed'])} files with ads")
            
        except Exception as e:
            logger.error(f"Error in ad removal analysis: {e}")
        
        return modifications