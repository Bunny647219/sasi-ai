#!/usr/bin/env python
"""
Simple launcher script for PyInstaller to avoid relative import issues.
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import and run the main module
from interview_corvus.main import main

if __name__ == "__main__":
    main()
