#!/usr/bin/env python3
"""
Detailed TSP Mutation Analysis
Statistical breakdown and visualization
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from tsp_mutation_benchmark import (
    build_distance_matrix, 
    swap_mutation, 
    inversion_mutation,
    run_ga
)

def analyze_mutation_diversity(mutation_func, n_samples=100):
    """Measure how much each mutation changes tour structure"""
    tour = np.arange(20)  # Sample 20-city tour
    distances = []
    
    for _ in range(n_samples):
        mutated = mutation_func(tour.copy())
        # Hamming distance (how many positions changed)
        distance = np.sum(tour != mutated)
        distances.append(distance)
    
    return {
        'mean': np.mean(distances),
        'std': np.std(distances),
        'min': np.min(distances),
        'max': np.max(distances)
    }

def convergence_stability(coords, mutation_func, n_runs=10):
    """Test convergence stability across multiple runs"""
    dist_matrix = build_distance_matrix(coords)
    final_distances = []
    
    for _ in range(n_runs):
        conv, _ = run_ga(dist_matrix, mutation_func, generations=100)
        final_distances.append(conv[-1])
    
    return {
        'mean': np.mean(final_distances),
        'std': np.std(final_distances),
        'cv': np.std(final_distances) / np.mean(final_distances),  # Coefficient of variation
        'best': np.min(final_distances),
        'worst': np.max(final_distances)
    }

def main():
    print("\n" + "="*70)
    print("DETAILED MUTATION ANALYSIS")
    print("="*70 + "\n")
    
    # Load data
    us = pd.read_csv('/mnt/user-data/uploads/us_cities.csv')
    us_coords = us[['LAT', 'LON']].values[:30]  # Use 30 cities
    
    print("Analyzing mutation operators on 30 US cities...\n")
    
    # Diversity analysis
    print("-" * 70)
    print("STRUCTURAL DISRUPTION (Hamming Distance on 20-city tour)")
    print("-" * 70)
    
    swap_div = analyze_mutation_diversity(swap_mutation)
    inv_div = analyze_mutation_diversity(inversion_mutation)
    
    print(f"Swap Mutation:       {swap_div['mean']:.1f} ± {swap_div['std']:.1f} positions changed")
    print(f"                     Range: [{swap_div['min']}, {swap_div['max']}]")
    print(f"Inversion Mutation:  {inv_div['mean']:.1f} ± {inv_div['std']:.1f} positions changed")
    print(f"                     Range: [{inv_div['min']}, {inv_div['max']}]")
    
    # Stability analysis
    print("\n" + "-" * 70)
    print("CONVERGENCE STABILITY (10 independent runs)")
    print("-" * 70)
    
    swap_stab = convergence_stability(us_coords, swap_mutation, n_runs=10)
    inv_stab = convergence_stability(us_coords, inversion_mutation, n_runs=10)
    
    print(f"\nSwap Mutation:")
    print(f"  Mean distance:     {swap_stab['mean']:,.0f} km")
    print(f"  Std deviation:     {swap_stab['std']:,.0f} km")
    print(f"  Coefficient of variation: {swap_stab['cv']:.3f}")
    print(f"  Best/Worst:        {swap_stab['best']:,.0f} / {swap_stab['worst']:,.0f} km")
    
    print(f"\nInversion Mutation:")
    print(f"  Mean distance:     {inv_stab['mean']:,.0f} km")
    print(f"  Std deviation:     {inv_stab['std']:,.0f} km")
    print(f"  Coefficient of variation: {inv_stab['cv']:.3f}")
    print(f"  Best/Worst:        {inv_stab['best']:,.0f} / {inv_stab['worst']:,.0f} km")
    
    # Interpretation
    print("\n" + "="*70)
    print("INTERPRETATION")
    print("="*70)
    
    if swap_div['mean'] > inv_div['mean']:
        print("✓ Swap mutation creates more structural disruption (higher exploration)")
    else:
        print("✓ Inversion mutation creates more structural disruption")
    
    if swap_stab['cv'] > inv_stab['cv']:
        print("✓ Swap mutation has higher variance (less consistent)")
    else:
        print("✓ Inversion mutation has higher variance")
    
    if inv_stab['mean'] < swap_stab['mean']:
        print(f"✓ Inversion produces better solutions on average ({((swap_stab['mean'] - inv_stab['mean']) / swap_stab['mean'] * 100):.1f}% improvement)")
    
    print("\n" + "="*70 + "\n")

if __name__ == '__main__':
    main()
