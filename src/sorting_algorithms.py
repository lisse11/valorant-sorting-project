"""
Valorant Scoreboard Sorting Algorithms
Author: Liiban
Date: November 2025

This program sorts Valorant players by their ACS (Average Combat Score).
It shows 4 different ways to sort the same list.
"""

import time
import random
import sys
import os

# Prevent import errors when running this file directly
if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def bubble_sort(players):
    """
    Bubble Sort - Compares two players next to each other and swaps them if needed
    
    How it works: Look at two players at a time. If the left one has lower ACS,
    swap them. Keep doing this until the list is sorted.
    
    Speed: Slow for big lists (checks n² times)
    Memory: Uses very little extra memory
    
    Args:
        players: List of player dictionaries with 'acs' scores
    
    Returns:
        tuple: (sorted_list, comparisons, swaps)
    """
    arr = players.copy()
    n = len(arr)
    comparisons = 0
    swaps = 0
    
    # Go through the list multiple times
    for i in range(n):
        # Compare each pair of neighbors
        for j in range(0, n-i-1):
            comparisons += 1
            # If left player has lower ACS than right, swap them (we want highest first)
            if arr[j]["acs"] < arr[j+1]["acs"]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swaps += 1
    
    return arr, comparisons, swaps


def selection_sort(players):
    """
    Selection Sort - Finds the highest ACS and moves it to the front
    
    How it works: Find the player with highest ACS in the unsorted part,
    then move them to the front of that section.
    
    Speed: Slow for big lists (checks n² times)
    Memory: Uses very little extra memory
    
    Args:
        players: List of player dictionaries with 'acs' scores
    
    Returns:
        tuple: (sorted_list, comparisons, swaps)
    """
    arr = players.copy()
    n = len(arr)
    comparisons = 0
    swaps = 0
    
    # Go through each position in the list
    for i in range(n):
        # Find the player with highest ACS in the remaining unsorted part
        max_idx = i
        for j in range(i+1, n):
            comparisons += 1
            if arr[j]["acs"] > arr[max_idx]["acs"]:
                max_idx = j
        # Put that player in the current position
        if max_idx != i:
            arr[i], arr[max_idx] = arr[max_idx], arr[i]
            swaps += 1
    
    return arr, comparisons, swaps


def insertion_sort(players):
    """
    Insertion Sort - Takes each player and puts them in the right spot
    
    How it works: Go through each player. For each one, slide them left
    until they're in the correct position among the already-sorted players.
    
    Speed: Slow for random lists, but FAST if list is almost sorted already
    Memory: Uses very little extra memory
    
    Args:
        players: List of player dictionaries with 'acs' scores
    
    Returns:
        tuple: (sorted_list, comparisons, swaps)
    """
    arr = players.copy()
    n = len(arr)
    comparisons = 0
    swaps = 0
    
    # Start from second player (first is already "sorted")
    for i in range(1, n):
        key = arr[i]  # This is the player we're placing
        j = i - 1
        
        # Slide this player left until they're in the right spot
        while j >= 0:
            comparisons += 1
            if arr[j]["acs"] < key["acs"]:  # If player on left has lower ACS
                arr[j+1] = arr[j]  # Move that player right
                swaps += 1
                j -= 1
            else:
                break  # Found the right spot
        arr[j+1] = key  # Place our player in the right spot
    
    return arr, comparisons, swaps


def merge_sort(players):
    """
    Merge Sort - Splits list in half repeatedly, then merges back in order
    
    How it works: 
    1. Split the list in half, then split those halves, until you have single players
    2. Merge pairs back together in sorted order
    3. Keep merging until you have one sorted list
    
    Speed: Fast even for big lists (checks n×log(n) times)
    Memory: Uses extra memory to store the split lists
    
    Args:
        players: List of player dictionaries with 'acs' scores
    
    Returns:
        tuple: (sorted_list, comparisons, swaps)
    """
    comparisons = [0]  # Use list so we can count in recursive calls
    
    def merge_sort_helper(arr):
        # Base case: list of 1 is already sorted
        if len(arr) <= 1:
            return arr
        
        # Split the list in half
        mid = len(arr) // 2
        left = merge_sort_helper(arr[:mid])   # Sort left half
        right = merge_sort_helper(arr[mid:]) # Sort right half
        
        # Merge the sorted halves
        return merge(left, right)
    
    def merge(left, right):
        """Combines two sorted lists into one sorted list"""
        result = []
        i = j = 0
        
        # Compare first items from each list, add the bigger one to result
        while i < len(left) and j < len(right):
            comparisons[0] += 1
            if left[i]["acs"] >= right[j]["acs"]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        
        # Add any leftover players from either list
        result.extend(left[i:])
        result.extend(right[j:])
        return result
    
    sorted_arr = merge_sort_helper(players.copy())
    return sorted_arr, comparisons[0], 0  # Merge sort doesn't swap, it rebuilds


# Test the algorithms
if __name__ == "__main__":
    # Test data based on real Valorant match
    test_players = [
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
    
    # Shuffle to make it unsorted
    random.shuffle(test_players)
    
    print("Testing Sorting Algorithms on Valorant Data")
    print("=" * 50)
    print("\nUnsorted:")
    for p in test_players:
        print(f"  {p['name']:20} ACS: {p['acs']}")
    
    print("\n" + "=" * 50)
    print("Algorithm Performance:")
    print("=" * 50)
    
    # Dictionary of all our sorting functions
    algorithms = {
        "Bubble Sort": bubble_sort,
        "Selection Sort": selection_sort,
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort
    }
    
    # Test each algorithm and print results
    for name, func in algorithms.items():
        start = time.perf_counter()
        sorted_players, comps, swaps = func(test_players)
        end = time.perf_counter()
        
        print(f"\n{name}:")
        print(f"  Time: {(end - start) * 1000000:.2f} μs")
        print(f"  Comparisons: {comps}")
        print(f"  Swaps: {swaps}")
    
    print("\n" + "=" * 50)
    print("Sorted Result:")
    print("=" * 50)
    sorted_players, _, _ = insertion_sort(test_players)
    for i, p in enumerate(sorted_players, 1):
        print(f"{i:2}. {p['name']:20} ACS: {p['acs']}")