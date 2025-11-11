import os
import re
from typing import Dict, List, Set
from ..utils.logger import logger

class DependencyResolver:
    def __init__(self):
        logger.info("DependencyResolver initialized")
    
    def analyze_class_dependencies(self, decompiled_dir: str) -> Dict[str, Set[str]]:
        """Analyze class dependencies in smali code"""
        dependencies = {
            'internal_classes': set(),
            'external_classes': set(),
            'android_classes': set(),
            'custom_classes': set()
        }
        
        try:
            smali_files = self._find_smali_files(decompiled_dir)
            
            for smali_file in smali_files:
                class_deps = self._extract_dependencies_from_file(smali_file)
                
                for dep in class_deps:
                    if dep.startswith('Landroid/'):
                        dependencies['android_classes'].add(dep)
                    elif dep.startswith(f'L{self._get_package_name(decompiled_dir)}'):
                        dependencies['internal_classes'].add(dep)
                    else:
                        dependencies['external_classes'].add(dep)
            
            logger.info(f"Dependency analysis: {len(dependencies['internal_classes'])} internal, "
                       f"{len(dependencies['external_classes'])} external, "
                       f"{len(dependencies['android_classes'])} Android classes")
            
        except Exception as e:
            logger.error(f"Error analyzing dependencies: {e}")
        
        return dependencies
    
    def _find_smali_files(self, decompiled_dir: str) -> List[str]:
        """Find all smali files"""
        smali_files = []
        for root, dirs, files in os.walk(decompiled_dir):
            for file in files:
                if file.endswith('.smali'):
                    smali_files.append(os.path.join(root, file))
        return smali_files
    
    def _extract_dependencies_from_file(self, smali_file: str) -> Set[str]:
        """Extract class dependencies from smali file"""
        dependencies = set()
        class_pattern = r'L([a-zA-Z0-9_$/]+);'
        
        try:
            with open(smali_file, 'r', encoding='utf-8') as file:
                content = file.read()
                matches = re.findall(class_pattern, content)
                
                for match in matches:
                    dependencies.add(f"L{match};")
        
        except Exception as e:
            logger.error(f"Error extracting dependencies from {smali_file}: {e}")
        
        return dependencies
    
    def _get_package_name(self, decompiled_dir: str) -> str:
        """Extract package name from decompiled APK"""
        manifest_path = os.path.join(decompiled_dir, 'AndroidManifest.xml')
        try:
            with open(manifest_path, 'r', encoding='utf-8') as f:
                content = f.read()
                # Simple package extraction - will be enhanced
                package_match = re.search(r'package="([^"]+)"', content)
                if package_match:
                    return package_match.group(1).replace('.', '/')
        except Exception as e:
            logger.warning(f"Could not extract package name: {e}")
        
        return "unknown"