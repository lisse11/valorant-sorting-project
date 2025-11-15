"""
Valorant Scoreboard Sorting - Simple Visualizations
Author: Liiban
Date: November 2025

Creates simple graphs showing algorithm performance.
"""

import matplotlib.pyplot as plt
from experiments import ValorantScoreboard
from sorting_algorithms import bubble_sort, selection_sort, insertion_sort, merge_sort


def test_all_algorithms(players):
    """
    Test all 4 algorithms on the same data.
    Returns their times in microseconds.
    """
    import time
    
    results = {}
    algorithms = {
        "Bubble Sort": bubble_sort,
        "Selection Sort": selection_sort,
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort
    }
    
    for name, func in algorithms.items():
        start = time.perf_counter()
        func(players)
        end = time.perf_counter()
        
        # Convert to microseconds
        results[name] = (end - start) * 1_000_000
    
    return results


def create_simple_bar_chart():
    """
    Create ONE simple bar chart showing all results.
    """
    print("Running experiments...")
    
    # Create scoreboard
    scoreboard = ValorantScoreboard()
    
    # Test 3 different scenarios
    competitive = scoreboard.generate_competitive_match()
    stomped = scoreboard.generate_stomped_match()
    real_data = scoreboard.load_real_match_data()
    
    # Test each scenario
    print("  Testing competitive match...")
    competitive_times = test_all_algorithms(competitive)
    
    print("  Testing stomped match...")
    stomped_times = test_all_algorithms(stomped)
    
    print("  Testing real match data...")
    real_times = test_all_algorithms(real_data)
    
    # Create graph
    print("\nCreating graph...")
    
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 5))
    fig.suptitle('Valorant Scoreboard Sorting: Algorithm Comparison', 
                 fontsize=16, fontweight='bold')
    
    algorithms = list(competitive_times.keys())
    
    # Chart 1: Competitive Match
    times1 = list(competitive_times.values())
    ax1.bar(algorithms, times1, color=['red', 'orange', 'green', 'blue'])
    ax1.set_title('Competitive Match\n(Nearly-Sorted)')
    ax1.set_ylabel('Time (microseconds)')
    ax1.tick_params(axis='x', rotation=45)
    
    # Chart 2: Stomped Match
    times2 = list(stomped_times.values())
    ax2.bar(algorithms, times2, color=['red', 'orange', 'green', 'blue'])
    ax2.set_title('Stomped Match\n(Team-Separated)')
    ax2.set_ylabel('Time (microseconds)')
    ax2.tick_params(axis='x', rotation=45)
    
    # Chart 3: Real Data
    times3 = list(real_times.values())
    bars = ax3.bar(algorithms, times3, color=['red', 'orange', 'green', 'blue'])
    ax3.set_title('Real Valorant Match\n(From Screenshot)')
    ax3.set_ylabel('Time (microseconds)')
    ax3.tick_params(axis='x', rotation=45)
    
    # Highlight fastest in each
    fastest_idx = times3.index(min(times3))
    bars[fastest_idx].set_edgecolor('gold')
    bars[fastest_idx].set_linewidth(3)
    
    plt.tight_layout()
    
    # Save
    import os
    os.makedirs('results/graphs', exist_ok=True)
    plt.savefig('results/graphs/simple_comparison.png', dpi=300, bbox_inches='tight')
    
    print("\nGraph saved to: results/graphs/simple_comparison.png")
    print(f"\n Winner on real data: {algorithms[fastest_idx]}")
    
    plt.show()


def create_text_summary():
    """
    Print simple text summary of results.
    """
    print("\n" + "="*60)
    print("SUMMARY OF RESULTS")
    print("="*60)
    
    scoreboard = ValorantScoreboard()
    
    # Test real match data
    real_data = scoreboard.load_real_match_data()
    results = test_all_algorithms(real_data)
    
    # Sort by speed (fastest first)
    sorted_results = sorted(results.items(), key=lambda x: x[1])
    
    print("\nRanking (Fastest to Slowest) on Real Valorant Data:")
    print("-" * 60)
    
    for rank, (name, time) in enumerate(sorted_results, 1):
        if rank == 1:
            print(f" {rank}. {name:20} {time:8.2f} μs  ⭐ FASTEST!")
        elif rank == 2:
            print(f" {rank}. {name:20} {time:8.2f} μs")
        elif rank == 3:
            print(f" {rank}. {name:20} {time:8.2f} μs")
        else:
            print(f"   {rank}. {name:20} {time:8.2f} μs")
    
    print("\n" + "="*60)
    print(f"CONCLUSION: {sorted_results[0][0]} is best for Valorant scoreboards!")
    print("="*60 + "\n")


if __name__ == "__main__":
    print("="*60)
    print("VALORANT SCOREBOARD SORTING - VISUALIZATION")
    print("="*60 + "\n")
    
    # Create text summary
    create_text_summary()
    
    # Create graph
    create_simple_bar_chart()
    
    print("\n All visualizations complete!")