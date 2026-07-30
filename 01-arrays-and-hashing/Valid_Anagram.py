# Intuition:
# An anagram requires both strings to have the exact same characters with the exact
# same frequencies. Comparing their lengths first provides an immediate guard clause.
# Using hash maps allows us to record and compare character frequencies efficiently.

# Approach:
# 1. Check if the lengths of 's' and 't' differ. If so, return False immediately.
# 2. Initialize two hash maps ('count1' and 'count2') to store character frequencies.
# 3. Iterate through indices of the strings simultaneously, updating character counts
#    with .get(char, 0) + 1 to safely handle new keys.
# 4. Compare the two hash maps for equality and return the result.

# Complexity:
# - Time complexity: O(n) where n is the length of the strings. We iterate over s and t once.
# - Space complexity: O(1) auxiliary space if restricted to the 26 lowercase English letters
#   (or O(k) where k is the size of the unique character set).


def anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    count1, count2 = {}, {}

    for i in range(len(s)):
        count1[s[i]] = count1.get(s[i], 0) + 1
        count2[t[i]] = count2.get(t[i], 0) + 1

    return count1 == count2

t1=input("Enter a string: ").strip()
t2=input("Enter another string: ").strip()
print(anagram(t1,t2))