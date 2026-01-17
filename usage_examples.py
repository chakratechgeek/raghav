#!/usr/bin/env python3
"""
Usage Examples: How to Use the TSP Mutation Benchmark
Standalone examples for custom implementations
"""
import numpy as np
from tsp_mutation_benchmark import (
    haversine_distance,
    build_distance_matrix,
    swap_mutation,
    inversion_mutation,
    run_ga,
    tour_distance
)

# ============================================================================
# EXAMPLE 1: Calculate Distance Between Two Cities
# ============================================================================
def example_distance_calculation():
    """Calculate distance between San Francisco and Los Angeles"""
    sf_lat, sf_lon = 37.7749, -122.4194
    la_lat, la_lon = 34.0522, -118.2437
    
    distance = haversine_distance(sf_lat, sf_lon, la_lat, la_lon)
    print(f"San Francisco to Los Angeles: {distance:.2f} km")

# ============================================================================
# EXAMPLE 2: Create Custom City Tour
# ============================================================================
def example_custom_tour():
    """Create and evaluate a custom tour"""
    # Define 5 cities (lat, lon)
    cities = np.array([
        [37.7749, -122.4194],  # San Francisco
        [34.0522, -118.2437],  # Los Angeles
        [33.4484, -112.0740],  # Phoenix
        [39.7392, -104.9903],  # Denver
        [36.1699, -115.1398],  # Las Vegas
    ])
    
    # Build distance matrix
    dist_matrix = build_distance_matrix(cities)
    
    # Define tour (city indices)
    tour = np.array([0, 1, 4, 2, 3])  # SF -> LA -> LV -> PHX -> DEN -> SF
    
    distance = tour_distance(tour, dist_matrix)
    print(f"Tour distance: {distance:.2f} km")
    
    # Try mutations
    swap_tour = swap_mutation(tour)
    inv_tour = inversion_mutation(tour)
    
    print(f"Original:  {tour} = {tour_distance(tour, dist_matrix):.0f} km")
    print(f"Swapped:   {swap_tour} = {tour_distance(swap_tour, dist_matrix):.0f} km")
    print(f"Inverted:  {inv_tour} = {tour_distance(inv_tour, dist_matrix):.0f} km")

# ============================================================================
# EXAMPLE 3: Run Custom GA Optimization
# ============================================================================
def example_custom_ga():
    """Run GA with custom parameters"""
    # Small test problem: 10 random cities
    np.random.seed(42)
    cities = np.random.rand(10, 2) * 10  # Random coordinates in 10x10 grid
    
    # Use simple Euclidean distance for grid
    n = len(cities)
    dist_matrix = np.zeros((n, n))
    for i in range(n):
        for j in range(i+1, n):
            dist = np.sqrt((cities[i,0] - cities[j,0])**2 + (cities[i,1] - cities[j,1])**2)
            dist_matrix[i,j] = dist_matrix[j,i] = dist
    
    # Run with inversion mutation
    print("\nRunning GA on 10-city grid problem...")
    convergence, best_tour = run_ga(
        dist_matrix, 
        inversion_mutation,
        pop_size=50,
        generations=100,
        mutation_rate=0.2
    )
    
    print(f"Initial distance: {convergence[0]:.2f}")
    print(f"Final distance:   {convergence[-1]:.2f}")
    print(f"Improvement:      {((convergence[0] - convergence[-1]) / convergence[0] * 100):.1f}%")
    print(f"Best tour:        {best_tour}")

# ============================================================================
# EXAMPLE 4: Compare Mutation Effects
# ============================================================================
def example_mutation_comparison():
    """Compare how mutations affect a specific tour"""
    tour = np.arange(10)  # Simple sequential tour
    
    print("\nOriginal tour:", tour)
    print("\nSwap mutations (5 samples):")
    for i in range(5):
        mutated = swap_mutation(tour)
        changed = np.sum(tour != mutated)
        print(f"  {mutated} ({changed} positions changed)")
    
    print("\nInversion mutations (5 samples):")
    for i in range(5):
        mutated = inversion_mutation(tour)
        changed = np.sum(tour != mutated)
        print(f"  {mutated} ({changed} positions changed)")

# ============================================================================
# EXAMPLE 5: Load and Process Your Own Dataset
# ============================================================================
def example_custom_dataset():
    """Template for loading custom CSV data"""
    import pandas as pd
    
    # Template: Load your CSV
    # df = pd.read_csv('your_data.csv')
    # coords = df[['latitude_column', 'longitude_column']].values
    
    # For demo, use US cities
    df = pd.read_csv('/mnt/user-data/uploads/us_cities.csv')
    coords = df[['LAT', 'LON']].values[:20]  # First 20 cities
    
    print(f"\nLoaded {len(coords)} cities")
    print(f"First city: {coords[0]}")
    
    # Build distance matrix
    dist_matrix = build_distance_matrix(coords)
    print(f"Distance matrix shape: {dist_matrix.shape}")
    print(f"Max distance: {dist_matrix.max():.2f} km")

# ============================================================================
# MAIN
# ============================================================================
def main():
    print("="*70)
    print("TSP MUTATION BENCHMARK - USAGE EXAMPLES")
    print("="*70)
    
    print("\n[EXAMPLE 1] Distance Calculation")
    print("-" * 70)
    example_distance_calculation()
    
    print("\n[EXAMPLE 2] Custom Tour Evaluation")
    print("-" * 70)
    example_custom_tour()
    
    print("\n[EXAMPLE 3] Custom GA Run")
    print("-" * 70)
    example_custom_ga()
    
    print("\n[EXAMPLE 4] Mutation Comparison")
    print("-" * 70)
    example_mutation_comparison()
    
    print("\n[EXAMPLE 5] Custom Dataset Loading")
    print("-" * 70)
    example_custom_dataset()
    
    print("\n" + "="*70)
    print("All examples completed successfully!")
    print("="*70 + "\n")

if __name__ == '__main__':
    main()
