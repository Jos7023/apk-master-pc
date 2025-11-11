#!/usr/bin/env python3
"""
Test script for APK Master Core Engine
Run this to verify Step 1 implementation
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from main.apk_handler import APKHandler
from main.smali_modifier import SmaliModifier
from main.patch_generator import PatchGenerator
from main.dependency_resolver import DependencyResolver
from utils.logger import logger

def test_core_engine():
    """Test core engine components"""
    print("🧪 Testing APK Master Core Engine...")
    
    try:
        # Test APK Handler
        print("1. Testing APK Handler...")
        apk_handler = APKHandler()
        deps = apk_handler.check_dependencies()
        print(f"   Dependencies: {deps}")
        
        # Test Smali Modifier
        print("2. Testing Smali Modifier...")
        smali_modifier = SmaliModifier()
        print("   Smali Modifier initialized")
        
        # Test Patch Generator
        print("3. Testing Patch Generator...")
        patch_generator = PatchGenerator()
        test_plan = patch_generator.create_patch_plan(
            {'test_modification': ['file1.smali']},
            'test.apk', 'test_patched.apk'
        )
        print(f"   Patch plan created: {test_plan['patch_id']}")
        
        # Test Dependency Resolver
        print("4. Testing Dependency Resolver...")
        dep_resolver = DependencyResolver()
        print("   Dependency Resolver initialized")
        
        print("✅ Core Engine tests completed successfully!")
        print("\n📋 Next steps:")
        print("   - Install apktool and ensure Java is available")
        print("   - Test with a sample APK file")
        print("   - Proceed to Step 2: AI Intelligence Layer")
        
        return True
        
    except Exception as e:
        print(f"❌ Core Engine test failed: {e}")
        return False

if __name__ == "__main__":
    test_core_engine()