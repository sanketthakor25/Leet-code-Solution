# Leet-code-Solution

# 1. Two Sum

- **Difficulty:** Easy
- **Topics:** Array, Hash Table
- **Problem Link:** [LeetCode #1 - Two Sum](https://leetcode.com)

---

## Intuition
Instead of checking every pair of numbers with nested loops ($O(n^2)$), we can remember the numbers we have already seen. As we iterate through the array, for each number `num`, we only need to check if its complement (`target - num`) has appeared earlier.

## Approach
1. Initialize an empty hash map (`seen`) to store each number and its index (`value -> index`).
2. Loop through the array with both index `i` and value `num`.
3. Calculate `complement = target - num`.
4. Check if `complement` exists in `seen`:
   - **If yes:** Return `[seen[complement], i]`.
   - **If no:** Store `seen[num] = i` and continue.

## Complexity Analysis
- **Time Complexity:** $O(n)$ — We traverse the list once, and hash map lookups take $O(1)$ average time.
- **Space Complexity:** $O(n)$ — In the worst case, we store up to $n$ elements in the hash map.

## Key Takeaway
Trading space (a hash map) for time reduces a quadratic brute-force search into a single linear pass—a standard pattern for pair-sum problems.
