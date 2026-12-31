class Solution(object):
    def removeDuplicates(self, nums):
        # Empty list has no unique elements to keep in place.
        if not nums:
            return 0

        # Slow pointer ("write"): next index where a confirmed unique value goes.
        # Index 0 is already unique by definition, so start writing at 1.
        write = 1

        # Fast pointer ("read"): scans the sorted array for new values.
        for read in range(1, len(nums)):
            # Because `nums` is sorted, duplicates are always adjacent.
            if nums[read] != nums[read - 1]:
                # Compact the new unique value into the front portion of `nums`.
                nums[write] = nums[read]
                write += 1

        # `write` equals the count of unique elements (k); elements past `write` are ignored.
        return write


# --- Verification / test harness (mutates `nums` in place) ---
nums = [1, 1, 2]
expectedNums = [1, 2]

k = Solution().removeDuplicates(nums)

# Confirm the returned unique count matches expectations before checking contents.
assert k == len(expectedNums)

# Only the first `k` slots are guaranteed to hold the deduplicated prefix.
for i in range(k):
    assert nums[i] == expectedNums[i]