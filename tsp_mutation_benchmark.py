#!/usr/bin/env python3
"""
TSP Mutation Comparison: Swap vs Inversion
Benchmark on real-world city datasets
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from typing import Tuple, List
import time

# ============================================================================
# DISTANCE CALCULATION
# ============================================================================
def haversine_distance(lat1, lon1, lat2, lon2):
    """Calculate great circle distance between two points (km)"""
    R = 6371  # Earth radius in km
    phi1, phi2 = np.radians(lat1), np.radians(lat2)
    dphi = np.radians(lat2 - lat1)
    dlambda = np.radians(lon2 - lon1)
    
    a = np.sin(dphi/2)**2 + np.cos(phi1) * np.cos(phi2) * np.sin(dlambda/2)**2
    return 2 * R * np.arcsin(np.sqrt(a))

def build_distance_matrix(coords):
    """Build full distance matrix"""
    n = len(coords)
    dist_matrix = np.zeros((n, n))
    for i in range(n):
        for j in range(i+1, n):
            dist = haversine_distance(coords[i,0], coords[i,1], coords[j,0], coords[j,1])
            dist_matrix[i,j] = dist_matrix[j,i] = dist
    return dist_matrix

def tour_distance(tour, dist_matrix):
    """Calculate total tour distance"""
    return sum(dist_matrix[tour[i], tour[i+1]] for i in range(len(tour)-1)) + dist_matrix[tour[-1], tour[0]]

# ============================================================================
# MUTATIONS
# ============================================================================
def swap_mutation(tour):
    """Swap two random cities"""
    tour = tour.copy()
    i, j = np.random.choice(len(tour), 2, replace=False)
    tour[i], tour[j] = tour[j], tour[i]
    return tour

def inversion_mutation(tour):
    """Reverse a random segment"""
    tour = tour.copy()
    i, j = sorted(np.random.choice(len(tour), 2, replace=False))
    tour[i:j+1] = tour[i:j+1][::-1]
    return tour

# ============================================================================
# GENETIC ALGORITHM
# ============================================================================
def ordered_crossover(parent1, parent2):
    """OX crossover preserving order"""
    size = len(parent1)
    child = [-1] * size
    i, j = sorted(np.random.choice(size, 2, replace=False))
    
    child[i:j+1] = parent1[i:j+1]
    ptr = (j + 1) % size
    for city in np.concatenate([parent2[j+1:], parent2[:j+1]]):
        if city not in child:
            child[ptr] = city
            ptr = (ptr + 1) % size
    return np.array(child)

def run_ga(dist_matrix, mutation_func, pop_size=100, generations=200, mutation_rate=0.2):
    """Run GA with specified mutation operator"""
    n_cities = len(dist_matrix)
    population = [np.random.permutation(n_cities) for _ in range(pop_size)]
    best_distances = []
    
    for gen in range(generations):
        # Evaluate fitness
        fitness = [1 / tour_distance(tour, dist_matrix) for tour in population]
        best_idx = np.argmax(fitness)
        best_distances.append(1 / fitness[best_idx])
        
        # Selection (tournament)
        new_pop = [population[best_idx].copy()]  # Elitism
        while len(new_pop) < pop_size:
            parent1 = population[np.argmax([fitness[i] for i in np.random.choice(pop_size, 5)])]
            parent2 = population[np.argmax([fitness[i] for i in np.random.choice(pop_size, 5)])]
            child = ordered_crossover(parent1, parent2)
            
            if np.random.random() < mutation_rate:
                child = mutation_func(child)
            new_pop.append(child)
        
        population = new_pop
    
    return best_distances, population[best_idx]

# ============================================================================
# BENCHMARK
# ============================================================================
def benchmark_mutations(coords, dataset_name, n_runs=5, sample_size=50):
    """Compare swap vs inversion mutation"""
    print(f"\n{'='*60}")
    print(f"DATASET: {dataset_name} ({len(coords)} cities, using {sample_size} for speed)")
    print(f"{'='*60}")
    
    # Sample for faster benchmark
    if len(coords) > sample_size:
        idx = np.random.choice(len(coords), sample_size, replace=False)
        coords = coords[idx]
    
    dist_matrix = build_distance_matrix(coords)
    
    swap_results = []
    inversion_results = []
    
    for run in range(n_runs):
        print(f"Run {run+1}/{n_runs}...", end=" ")
        
        # Swap mutation
        t0 = time.time()
        swap_conv, _ = run_ga(dist_matrix, swap_mutation, generations=150)
        swap_time = time.time() - t0
        swap_results.append(swap_conv)
        
        # Inversion mutation
        t0 = time.time()
        inv_conv, _ = run_ga(dist_matrix, inversion_mutation, generations=150)
        inv_time = time.time() - t0
        inversion_results.append(inv_conv)
        
        print(f"✓ (Swap: {swap_time:.1f}s, Inversion: {inv_time:.1f}s)")
    
    # Calculate statistics
    swap_avg = np.mean(swap_results, axis=0)
    inv_avg = np.mean(inversion_results, axis=0)
    
    swap_final = np.mean([r[-1] for r in swap_results])
    inv_final = np.mean([r[-1] for r in inversion_results])
    
    improvement = ((swap_final - inv_final) / swap_final) * 100
    
    # Find convergence point (95% of final distance)
    swap_conv_gen = np.argmax(swap_avg <= swap_avg[-1] * 1.05)
    inv_conv_gen = np.argmax(inv_avg <= inv_avg[-1] * 1.05)
    
    print(f"\n{'─'*60}")
    print(f"RESULTS:")
    print(f"{'─'*60}")
    print(f"Swap Mutation:       {swap_final:,.0f} km (converged at gen {swap_conv_gen})")
    print(f"Inversion Mutation:  {inv_final:,.0f} km (converged at gen {inv_conv_gen})")
    print(f"Improvement:         {improvement:+.1f}% (inversion {'BETTER' if improvement > 0 else 'WORSE'})")
    print(f"Speed advantage:     {abs(swap_conv_gen - inv_conv_gen)} generations")
    
    return swap_avg, inv_avg, dataset_name

# ============================================================================
# MAIN
# ============================================================================
def main():
    # Load datasets
    us = pd.read_csv('/mnt/user-data/uploads/us_cities.csv')
    world = pd.read_csv('/mnt/user-data/uploads/world_capitals.csv')
    
    us_coords = us[['LAT', 'LON']].values
    world_coords = world[['CapitalLatitude', 'CapitalLongitude']].values
    
    # Benchmark both
    results = []
    results.append(benchmark_mutations(us_coords, "US Cities", n_runs=3, sample_size=50))
    results.append(benchmark_mutations(world_coords, "World Capitals", n_runs=3, sample_size=50))
    
    # Plot comparison
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    for idx, (swap_avg, inv_avg, name) in enumerate(results):
        ax = axes[idx]
        ax.plot(swap_avg, label='Swap Mutation', linewidth=2, alpha=0.8)
        ax.plot(inv_avg, label='Inversion Mutation', linewidth=2, alpha=0.8)
        ax.set_xlabel('Generation')
        ax.set_ylabel('Tour Distance (km)')
        ax.set_title(f'{name}: Convergence Comparison')
        ax.legend()
        ax.grid(alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('/mnt/user-data/outputs/mutation_comparison.png', dpi=150, bbox_inches='tight')
    print(f"\n{'='*60}")
    print("Plot saved: mutation_comparison.png")
    print(f"{'='*60}\n")

if __name__ == '__main__':
    main()
