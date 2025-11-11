import json
import yaml
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any
from ..utils.logger import logger
from ..utils.file_utils import FileUtils

class PatchGenerator:
    def __init__(self):
        self.patches_dir = "generated_patches"
        FileUtils.ensure_directory(self.patches_dir)
        logger.info("PatchGenerator initialized")
    
    def create_patch_plan(self, modifications: Dict[str, Any], 
                         original_apk: str, target_apk: str) -> Dict[str, Any]:
        """Create a structured patch plan"""
        patch_id = f"patch_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        patch_plan = {
            'patch_id': patch_id,
            'timestamp': datetime.now().isoformat(),
            'original_apk': original_apk,
            'target_apk': target_apk,
            'modifications': modifications,
            'steps': [],
            'rollback_info': {},
            'risk_assessment': 'low'  # Will be enhanced with AI
        }
        
        # Generate steps based on modifications
        if 'ad_networks_removed' in modifications:
            patch_plan['steps'].append({
                'step': 1,
                'action': 'remove_ads',
                'target_files': modifications['ad_networks_removed'],
                'description': 'Remove advertisement networks and related code'
            })
        
        logger.info(f"Created patch plan: {patch_id}")
        return patch_plan
    
    def save_patch_plan(self, patch_plan: Dict[str, Any]) -> str:
        """Save patch plan to file"""
        patch_file = Path(self.patches_dir) / f"{patch_plan['patch_id']}.json"
        
        try:
            with open(patch_file, 'w', encoding='utf-8') as f:
                json.dump(patch_plan, f, indent=2, ensure_ascii=False)
            
            logger.info(f"Patch plan saved: {patch_file}")
            return str(patch_file)
            
        except Exception as e:
            logger.error(f"Error saving patch plan: {e}")
            return ""
    
    def load_patch_plan(self, patch_file: str) -> Dict[str, Any]:
        """Load patch plan from file"""
        try:
            with open(patch_file, 'r', encoding='utf-8') as f:
                patch_plan = json.load(f)
            
            logger.info(f"Patch plan loaded: {patch_file}")
            return patch_plan
            
        except Exception as e:
            logger.error(f"Error loading patch plan: {e}")
            return {}