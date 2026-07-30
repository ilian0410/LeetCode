"""
        Intuition:
        A set in Python can only store unique elements. If the original array contains
        any duplicates, creating a set from it will automatically remove them, resulting
        in a smaller size compared to the original list.

        Approach:
        1. Convert the input list 'nums' into a set using 'set(nums)' to filter out duplicates.
        2. Compare the length of the original list with the length of the newly created set.
        3. If the lengths are different, it means duplicates were present (return True).
           If they are equal, all elements are unique (return False).

        Complexity:
        - Time complexity: O(n) because building a set requires iterating through all n elements.
        - Space complexity: O(n) for the worst-case scenario where the set stores all n elements.
        """


def duplicate(nums: list[int]) -> bool :
    return len(nums) != len(set(nums))
nums1=[1,2,3,4,5]
print(duplicate(nums1))
nums2=[1,2,3,4,3]
print(duplicate(nums2))