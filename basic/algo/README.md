# Algorithms: Interview Practice

This folder contains 16 classic exercises for practicing fundamentals often
tested in interviews. Try each function in `exercices/` first, then compare
your approach with the corresponding file in `sol/`.

## Exercises

| # | Topic | Main technique |
| --- | --- | --- |
| 01 | Linear search | Traversal |
| 02 | Binary search | Divide and conquer |
| 03 | Two Sum | Hash map |
| 04 | Palindrome | Two pointers |
| 05 | Anagrams | Counting / hash map |
| 06 | Merge two sorted arrays | Two pointers |
| 07 | Valid parentheses | Stack |
| 08 | Maximum subarray sum | Kadane's algorithm / dynamic programming |
| 09 | Remove duplicates from a sorted array | Two pointers |
| 10 | Merge intervals | Sorting and sweep |
| 11 | Longest substring without repeating characters | Sliding window |
| 12 | Reverse a linked list | Pointers |
| 13 | Detect a cycle in a linked list | Floyd's tortoise and hare |
| 14 | Shortest path in an unweighted graph | Breadth-first search (BFS) |
| 15 | Climbing stairs | Dynamic programming |
| 16 | Fibonacci and binomial coefficient | Recursion (iterative bonus) |

## Common techniques

### 1. Understand the problem before coding

Clarify the input and output formats, constraints, duplicates, expected order,
and behavior for empty or invalid input. Write one or two examples, then
identify edge cases.

### 2. Analyze complexity

Express time and extra space in terms of input size `n`:

- `O(1)`: constant work or memory.
- `O(log n)`: the search space is reduced at each step, as in binary search.
- `O(n)`: one or a few linear passes.
- `O(n log n)`: often the cost of sorting.
- `O(n²)`: often two nested passes.

Evaluate time and space separately. A hash map can reduce a quadratic-time
solution to `O(n)` time at the cost of `O(n)` extra space.

### 3. Start with a simple solution, then improve it

Brute force is often a useful starting point. Verify its correctness, analyze
its complexity, then look for a data structure or invariant that avoids
repeating work. An optimization is only useful if it preserves the expected
behavior.

### 4. Arrays and strings

- **Two pointers**: move inward from both ends, or traverse two sorted
  sequences. Useful for palindromes and merging.
- **Sliding window**: maintain a valid window and move it without recalculating
  its entire contents. Useful for contiguous subarrays or substrings.
- **Hash map / set**: count occurrences or check membership in average `O(1)`
  time. Useful for Two Sum and anagrams.
- **Sort and sweep**: sort the elements, then scan once to combine ranges or
  detect overlaps.

### 5. Stacks and queues

- A **stack** is last in, first out (LIFO). It works well for parentheses,
  expression parsing, and iterative depth-first traversals.
- A **queue** is first in, first out (FIFO). Breadth-first search (BFS) visits
  a graph in order of increasing distance and finds a shortest path in an
  unweighted graph.

When traversing a graph, keep a `visited` set to avoid revisiting vertices or
getting stuck in a cycle.

### 6. Binary search

For sorted data, compare the middle element with the target and discard the
half that cannot contain it. This takes `O(log n)` time. Keep the search
bounds clear and check edge cases (empty input, one element, missing target).

### 7. Linked lists and pointers

Keep a reference to the next node before changing a link. To detect a cycle,
move a slow pointer by one node and a fast pointer by two; they meet if a cycle
exists. These techniques use `O(1)` extra space.

### 8. Divide and conquer and recursion

Break the problem into smaller subproblems, solve them, then combine the
results. Always define the base case and make sure each call moves closer to
it. Also consider the call-stack depth.

### 9. Dynamic programming

When subproblems repeat, store their results (memoization) or compute them in
a defined order (tabulation). Identify:

1. the state that describes a subproblem;
2. the recurrence relation;
3. the base cases;
4. the computation order and required memory.

For climbing stairs, the number of ways to reach step `n` depends on the
results for `n - 1` and `n - 2`; only the two previous values are needed.

## Interview tips

Explain the idea before implementing it, justify the invariant you maintain,
then state the complexity. After coding, test empty input, a single element,
duplicates, extreme values, and a case where no answer exists. The provided
solutions include small executable assertions.
