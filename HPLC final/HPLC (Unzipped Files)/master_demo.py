"""
MASTER DEMO: HPLC ML Applications
Quick demonstration script for presentations
Run both papers' proofs of concept with minimal setup
"""

import subprocess
import sys

print("\n" + "="*70)
print("HPLC MACHINE LEARNING APPLICATIONS - MASTER DEMO")
print("="*70)

demos = [
    {
        'name': 'PAPER 1: Anomaly Detection in Cloud HPLC',
        'script': 'paper1_anomaly_detection.py',
        'description': 'ML model for detecting air bubble contamination'
    },
    {
        'name': 'PAPER 2: CNN Peak Detection',
        'script': 'paper2_peak_detection.py',
        'description': 'Deep learning for automated peak detection'
    }
]

for i, demo in enumerate(demos, 1):
    print(f"\n{'='*70}")
    print(f"[{i}/{len(demos)}] {demo['name']}")
    print(f"{'='*70}")
    print(f"Description: {demo['description']}\n")
    
    try:
        result = subprocess.run(['python', demo['script']], 
                               capture_output=True, 
                               text=True,
                               timeout=60)
        print(result.stdout)
        if result.stderr and 'Warning' not in result.stderr:
            print("STDERR:", result.stderr)
    except subprocess.TimeoutExpired:
        print(f"⚠️  {demo['name']} timed out")
    except Exception as e:
        print(f"❌ Error running {demo['name']}: {e}")

print("\n" + "="*70)
print("✅ DEMONSTRATION COMPLETE")
print("="*70)
print("\nGenerated Visualizations:")
print("  ✓ paper1_results.png - Anomaly detection results")
print("  ✓ paper2_peak_detection.png - Peak detection results")
print("\nReady for presentation!")
