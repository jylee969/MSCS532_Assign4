import random
import time
import sys

# Increase recursion depth just in case for large datasets
sys.setrecursionlimit(5000)

def max_heapify(array, heap_size, root_index):
    """
    Maintains the max-heap property for a given subtree.
    Compares a parent node with its left and right children,
    and moves the largest value to the parent position.
    """
    largest_node = root_index
    left_child = 2 * root_index + 1
    right_child = 2 * root_index + 2

    # Verify if the left child exists and is larger than the current largest element
    if left_child < heap_size and array[left_child] > array[largest_node]:
        largest_node = left_child

    # Verify if the right child exists and is larger than the current largest element
    if right_child < heap_size and array[right_child] > array[largest_node]:
        largest_node = right_child

    # If the parent is not the largest, perform a swap and propagate down
    if largest_node != root_index:
        array[root_index], array[largest_node] = array[largest_node], array[root_index]
        # Recursively fix the modified sub-tree
        max_heapify(array, heap_size, largest_node)

def heapsort(array):
    """
    Sorts an array using the Heapsort algorithm.
    Phase 1: Rearranges the array elements into a valid max-heap.
    Phase 2: Repeatedly pulls the maximum element out and rebuilds the heap.
    """
    total_elements = len(array)

    # Phase 1: Build the max-heap starting from the lowest non-leaf nodes
    for current_index in range(total_elements // 2 - 1, -1, -1):
        max_heapify(array, total_elements, current_index)

    # Phase 2: Pull elements out one by one from the top of the heap
    for current_index in range(total_elements - 1, 0, -1):
        # Swap the top element (maximum value) with the last element of the active heap
        array[0], array[current_index] = array[current_index], array[0]
        # Restabilize the max-heap property on the remaining smaller heap
        max_heapify(array, current_index, 0)
        
    return array

def merge_sort(array):
    """
    Standard divide-and-conquer Merge Sort implementation.
    Splits the array into halves, recursively sorts them, and merges them.
    """
    if len(array) > 1:
        midpoint = len(array) // 2
        left_half = array[:midpoint]
        right_half = array[midpoint:]

        merge_sort(left_half)
        merge_sort(right_half)

        i = j = k = 0
        # Merge elements back into the main array in sorted order
        while i < len(left_half) and j < len(right_half):
            if left_half[i] < right_half[j]:
                array[k] = left_half[i]
                i += 1
            else:
                array[k] = right_half[j]
                j += 1
            k += 1

        # Check for any remaining elements
        while i < len(left_half):
            array[k] = left_half[i]
            i += 1
            k += 1

        while j < len(right_half):
            array[k] = right_half[j]
            j += 1
            k += 1
    return array

def quicksort(array, low=0, high=None):
    """
    In-place Quicksort implementation using the Lomuto partition scheme.
    Uses the last element as the default pivot point.
    """
    if high is None:
        high = len(array) - 1

    if low < high:
        # Determine the partitioning index
        pivot_index = _partition(array, low, high)
        # Recursively sort elements before and after partition
        quicksort(array, low, pivot_index - 1)
        quicksort(array, pivot_index + 1, high)
    return array

def _partition(array, low, high):
    """Helper method to place the pivot in its correct sorted position"""
    pivot = array[high]
    i = low - 1
    for j in range(low, high):
        if array[j] <= pivot:
            i += 1
            array[i], array[j] = array[j], array[i]
    array[i + 1], array[high] = array[high], array[i + 1]
    return i + 1

def generate_benchmark_data(data_size, data_type):
    """
    Generates test arrays based on specific distribution styles:
    'random'  - Unordered numbers
    'sorted'  - Sequentially ascending values
    'reverse' - Sequentially descending values
    """
    if data_type == 'random':
        return [random.randint(1, 10000) for _ in range(data_size)]
    elif data_type == 'sorted':
        return list(range(data_size))
    elif data_type == 'reverse':
        return list(range(data_size, 0, -1))
    return [] 

def run_sorting_benchmark():
    """
    Runs empirical evaluation loops across different sizes and 
    distributions to gather execution runtime data for all 3 algorithms
    """
    test_sizes = [500, 1000, 2000]
    distributions = ['random', 'sorted', 'reverse']
    
    header = f"{'Size':<6} | {'Distribution':<12} | {'Heapsort (s)':<13} | {'Merge Sort (s)':<15} | {'Quicksort (s)':<14}"
    print("=" * len(header))
    print(header)
    print("=" * len(header)) 
    
    for size in test_sizes:
        for dist in distributions:
            # Generate clean, identical copies of the baseline distribution array
            base_data = generate_benchmark_data(size, dist)
            data_heap = list(base_data)
            data_merge = list(base_data)
            data_quick = list(base_data)
            data_builtin = list(base_data)
            
            # 1. Record Heapsort Execution
            start = time.perf_counter()
            heapsort(data_heap)
            heapsort_time = time.perf_counter() - start
            
            # 2. Record Merge Sort Execution
            start = time.perf_counter()
            merge_sort(data_merge)
            merge_time = time.perf_counter() - start
            
            # 3. Record Quicksort Execution (with recursion protection)
            try:
                start = time.perf_counter()
                quicksort(data_quick)
                quick_time = f"{time.perf_counter() - start:<14.6f}"
            except RecursionError:
                quick_time = f"{'RECURSION ERR':<14}"
           
            
            print(f"{size:<6} | {dist:<12} | {heapsort_time:<13.6f} | {merge_time:<15.6f} | {quick_time}")
    print("-" * len(header))
 
if __name__ == "__main__":
    run_sorting_benchmark()