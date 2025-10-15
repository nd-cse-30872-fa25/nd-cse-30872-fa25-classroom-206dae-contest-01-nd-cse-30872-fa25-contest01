#! bin/env/python3

import sys
import itertools

OPS = ['+', '-', '*']

def apply(a, op, b):
    if op == '+': return a + b
    if op == '-': return a - b
    if op == '*': return a * b
    raise ValueError("Unknown op")

def evaluate_ops(ops):
    o0,o1,o2,o3,o4,o5,o6,o7 = ops
    right_inner = apply(2, o7, 1)
    right_from3 = apply(3, o6, right_inner)
    right_from4 = apply(4, o5, right_from3)
    right = apply(5, o4, right_from4)

    left9_8 = apply(9, o0, 8)
    left_to7 = apply(left9_8, o1, 7)
    left_to6 = apply(left_to7, o2, 6)

    total = apply(left_to6, o3, right)
    return total

def format_expr(ops):
    o0,o1,o2,o3,o4,o5,o6,o7 = ops
    return f"(((9 {o0} 8) {o1} 7) {o2} 6) {o3} (5 {o4} (4 {o5} (3 {o6} (2 {o7} 1))))"

def find_solution(target):
    for ops in itertools.product(OPS, repeat=8):
        if evaluate_ops(ops) == target:
            return format_expr(ops)
    return None

def main():
    lines = [line.strip() for line in sys.stdin if line.strip() != ""]
    for line in lines:
        try:
            target = int(line)
        except ValueError:
            print("Invalid input:", line)
            continue
        sol = find_solution(target)
        if sol:
            print(f"{sol} = {target}")
        else:
            print("No solution")

if __name__ == "__main__":
    main()

