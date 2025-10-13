"""
This program computes the largest possible permutation that can be formed
from a given permutation of the first N natural numbers using at most K swaps.
"""
import sys

def largest_permutation(n, k, arr):
    """
    Rearrange the given permutation into the largest possible order
    using at most k swaps.
    """
    position_dict = {num: i for i, num in enumerate(arr)}

    current = 0
    while k > 0 and current < n:
        desired_val = n - current
        if arr[current] != desired_val:
            swap_idx = position_dict[desired_val]
            position_dict[arr[current]], position_dict[arr[swap_idx]] = swap_idx, current
            arr[current], arr[swap_idx] = arr[swap_idx], arr[current]
            k -= 1
        current += 1
    return arr


def main():
    """
    Read multiple test cases from standard input and print the largest
    permutation for each one.
    """
    input_data = sys.stdin.read().strip().splitlines()
    for i in range(0, len(input_data), 2):
        n_numbers, k_swaps = map(int, input_data[i].split())
        perm_list = list(map(int, input_data[i + 1].split()))
        print(' '.join(map(str, largest_permutation(n_numbers, k_swaps, perm_list))))


if __name__ == "__main__":
    main()
