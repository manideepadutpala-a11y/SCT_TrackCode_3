#!/usr/bin/env python3
"""
Quick verification script - Check frontend setup is complete
"""

import os
import sys
from pathlib import Path

def check_file(path, description):
    """Check if file exists"""
    if Path(path).exists():
        print(f"✅ {description:40} {path}")
        return True
    else:
        print(f"❌ {description:40} {path}")
        return False

def main():
    print("=" * 80)
    print("🌐 FRONTEND BUILD VERIFICATION")
    print("=" * 80)
    
    all_good = True
    
    # Check frontend files
    print("\n📄 Frontend Files:")
    files_to_check = [
        ('frontend.html', 'Web Interface'),
        ('src/app.py', 'Flask Backend Server'),
        ('requirements.txt', 'Python Dependencies'),
        ('FRONTEND_GUIDE.md', 'Frontend Setup Guide'),
        ('FRONTEND_SUMMARY.md', 'Frontend Summary'),
    ]
    
    for file_path, description in files_to_check:
        if not check_file(file_path, description):
            all_good = False
    
    # Check if Flask is installed
    print("\n🐍 Python Dependencies:")
    try:
        import flask
        print(f"✅ Flask installed              Version: {flask.__version__}")
    except ImportError:
        print(f"❌ Flask NOT installed          Install: pip install flask")
        all_good = False
    
    try:
        import flask_cors
        print(f"✅ Flask-CORS installed         Version: {flask_cors.__version__}")
    except ImportError:
        print(f"❌ Flask-CORS NOT installed     Install: pip install flask-cors")
        all_good = False
    
    # Check ML dependencies
    try:
        import sklearn
        print(f"✅ scikit-learn installed       Version: {sklearn.__version__}")
    except ImportError:
        print(f"❌ scikit-learn NOT installed")
        all_good = False
    
    # Check model
    print("\n🤖 Model:")
    if Path('models/svm_cats_dogs.joblib').exists():
        size_mb = Path('models/svm_cats_dogs.joblib').stat().st_size / (1024*1024)
        print(f"✅ SVM Model exists             Size: {size_mb:.1f} MB")
    else:
        print(f"⚠️  SVM Model not found          Train: python src/cats_vs_dogs_svm.py --mode train --train-dir data/train")
    
    # Summary
    print("\n" + "=" * 80)
    if all_good:
        print("✨ FRONTEND SETUP COMPLETE!")
        print("\n🚀 Quick Start:")
        print("   1. pip install -r requirements.txt")
        print("   2. python src/cats_vs_dogs_svm.py --mode train --train-dir data/demo")
        print("   3. python src/app.py")
        print("   4. Open: http://127.0.0.1:5000")
        print("\n📚 Full Guide: See FRONTEND_GUIDE.md")
        return 0
    else:
        print("❌ Some components are missing")
        print("\n💡 Install Flask:")
        print("   pip install -r requirements.txt")
        return 1

if __name__ == "__main__":
    sys.exit(main())
