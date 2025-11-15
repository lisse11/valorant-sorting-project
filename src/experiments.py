"""
Valorant Scoreboard Sorting Experiments
Author: Liiban
Date: November 2025

Runs experiments to compare sorting algorithm performance
on different Valorant match scenarios.
"""

import random
import time
from sorting_algorithms import bubble_sort, selection_sort, insertion_sort, merge_sort


class ValorantScoreboard:
    """Generates realistic Valorant match data for testing"""
    
    def __init__(self, num_players=10):
        self.num_players = num_players
        self.players = []
    
    def generate_competitive_match(self):
        """
        Competitive match - scores are tightly clustered and nearly-sorted
        Based on real Valorant competitive matches where top players
        have similar scores
        """
        self.players = []
        
        # Top tier (close scores: 210-250)
        for i in range(4):
            self.players.append({
                "name": f"Player{i+1}",
                "acs": random.randint(210, 250)
            })
        
        # Middle tier (180-210)
        for i in range(3):
            self.players.append({
                "name": f"Player{i+5}",
                "acs": random.randint(180, 210)
            })
        
        # Bottom tier (120-180)
        for i in range(3):
            self.players.append({
                "name": f"Player{i+8}",
                "acs": random.randint(120, 180)
            })
        
        # Shuffle slightly (makes it nearly-sorted)
        random.shuffle(self.players)
        return self.players.copy()
    
    def generate_stomped_match(self):
        """
        One-sided match - clear winner and loser teams
        Winners: 220-280 ACS
        Losers: 100-160 ACS
        """
        self.players = []
        
        # Winning team (5 players)
        for i in range(5):
            self.players.append({
                "name": f"Winner{i+1}",
                "acs": random.randint(220, 280)
            })
        
        # Losing team (5 players)
        for i in range(5):
            self.players.append({
                "name": f"Loser{i+1}",
                "acs": random.randint(100, 160)
            })
        
        return self.players.copy()
    
    def generate_chaotic_match(self):
        """
        Chaotic match - completely random performance
        All players: 100-300 ACS
        """
        self.players = []
        for i in range(self.num_players):
            self.players.append({
                "name": f"Player{i+1}",
                "acs": random.randint(100, 300)
            })
        return self.players.copy()
    
    def load_real_match_data(self):
        """Load actual Valorant match data from screenshot"""
        self.players = [
            {"name": "LTS michey", "acs": 245},
            {"name": "LTS Nex", "acs": 229},
            {"name": "LTS Wanted", "acs": 220},
            {"name": "LTS Nitro", "acs": 214},
            {"name": "RV RxYaL", "acs": 203},
            {"name": "LTS Belyaks1", "acs": 202},
            {"name": "RV quantumrino", "acs": 198},
            {"name": "RV BALJEED", "acs": 189},
            {"name": "RV YoungOne", "acs": 187},
            {"name": "RV Varlas", "acs": 148}
        ]
        random.shuffle(self.players)
        return self.players.copy()


def run_single_experiment(scenario_name, generate_func, num_trials=100):
    """
    Run experiment on a single scenario
    
    Args:
        scenario_name: Name of the scenario
        generate_func: Function to generate test data
        num_trials: Number of times to run each algorithm
    
    Returns:
        dict: Results for each algorithm
    """
    algorithms = {
        "Bubble Sort": bubble_sort,
        "Selection Sort": selection_sort,
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort
    }
    
    results = {}
    
    print(f"\nTesting: {scenario_name}")
    print("-" * 50)
    
    for algo_name, algo_func in algorithms.items():
        times = []
        comparisons_list = []
        swaps_list = []
        
        # Run multiple trials
        for _ in range(num_trials):
            # Generate fresh data each trial
            players = generate_func()
            
            # Time the sort
            start = time.perf_counter()
            _, comps, swaps = algo_func(players)
            end = time.perf_counter()
            
            times.append((end - start) * 1_000_000)  # Convert to microseconds
            comparisons_list.append(comps)
            swaps_list.append(swaps)
        
        # Calculate averages
        avg_time = sum(times) / len(times)
        avg_comps = sum(comparisons_list) / len(comparisons_list)
        avg_swaps = sum(swaps_list) / len(swaps_list)
        
        results[algo_name] = {
            "time": avg_time,
            "comparisons": avg_comps,
            "swaps": avg_swaps
        }
        
        print(f"{algo_name:20} {avg_time:8.2f} μs  {avg_comps:6.1f} comps  {avg_swaps:6.1f} swaps")
    
    return results


def run_all_experiments():
    """Run all experiments and return results"""
    
    scoreboard = ValorantScoreboard()
    
    all_results = {}
    
    print("=" * 60)
    print("VALORANT SCOREBOARD SORTING EXPERIMENTS")
    print("=" * 60)
    print("Running 100 trials per algorithm per scenario...")
    
    # Scenario 1: Competitive Match (Nearly-Sorted)
    all_results["Competitive Match"] = run_single_experiment(
        "Competitive Match (Nearly-Sorted)",
        scoreboard.generate_competitive_match,
        num_trials=100
    )
    
    # Scenario 2: Stomped Match (Team-Separated)
    all_results["Stomped Match"] = run_single_experiment(
        "Stomped Match (One-Sided)",
        scoreboard.generate_stomped_match,
        num_trials=100
    )
    
    # Scenario 3: Chaotic Match (Random)
    all_results["Chaotic Match"] = run_single_experiment(
        "Chaotic Match (Random)",
        scoreboard.generate_chaotic_match,
        num_trials=100
    )
    
    # Scenario 4: Real Match Data
    all_results["Real Match"] = run_single_experiment(
        "Real Valorant Match Data",
        scoreboard.load_real_match_data,
        num_trials=100
    )
    
    print("\n" + "=" * 60)
    print("EXPERIMENTS COMPLETE")
    print("=" * 60)
    
    return all_results


if __name__ == "__main__":
    results = run_all_experiments()
    
    print("\n" + "=" * 60)
    print("SUMMARY: BEST ALGORITHM PER SCENARIO")
    print("=" * 60)
    
    for scenario, data in results.items():
        fastest = min(data.items(), key=lambda x: x[1]["time"])
        print(f"\n{scenario}:")
        print(f"  Winner: {fastest[0]} ({fastest[1]['time']:.2f} μs)")