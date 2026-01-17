#!/usr/bin/env python3
"""
Quick Run: TSP Mutation Comparison
Single-command benchmark execution
"""
import subprocess
import sys
from pathlib import Path

def main():
    print("\n" + "="*60)
    print("TSP MUTATION COMPARISON - QUICK RUN")
    print("="*60 + "\n")
    
    # Check dependencies
    try:
        import numpy
        import pandas
        import matplotlib
        print("✓ Dependencies installed")
    except ImportError as e:
        print(f"✗ Missing dependency: {e.name}")
        print("\nInstall with: pip install numpy pandas matplotlib")
        sys.exit(1)
    
    # Check datasets
    data_path = Path("/mnt/user-data/uploads")
    us_cities = data_path / "us_cities.csv"
    world_capitals = data_path / "world_capitals.csv"
    
    if not us_cities.exists() or not world_capitals.exists():
        print("✗ Datasets not found")
        print(f"   Expected: {us_cities}")
        print(f"   Expected: {world_capitals}")
        sys.exit(1)
    
    print(f"✓ Datasets found ({us_cities.stat().st_size // 1024}KB + {world_capitals.stat().st_size // 1024}KB)")
    
    # Run benchmark
    print("\n" + "-"*60)
    print("RUNNING BENCHMARK...")
    print("-"*60 + "\n")
    
    script_path = Path(__file__).parent / "tsp_mutation_benchmark.py"
    result = subprocess.run([sys.executable, str(script_path)], 
                          capture_output=False, text=True)
    
    if result.returncode != 0:
        print("\n✗ Benchmark failed")
        sys.exit(1)
    
    # Verify output
    output_path = Path("/mnt/user-data/outputs/mutation_comparison.png")
    if output_path.exists():
        print(f"\n✓ Plot saved: {output_path}")
        print(f"  Size: {output_path.stat().st_size // 1024}KB")
    else:
        print("\n✗ Plot not generated")
    
    print("\n" + "="*60)
    print("BENCHMARK COMPLETE")
    print("="*60 + "\n")

if __name__ == '__main__':
    main()
