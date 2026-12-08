class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Dictionary to store the last seen index of each character
        last_seen = {}
        left = 0
        max_length = 0

        for right, char in enumerate(s):
            # If the character is already in the current window, move left pointer
            if char in last_seen and last_seen[char] >= left:
                left = last_seen[char] + 1
            
            # Update the character's latest index
            last_seen[char] = right
            
            # Calculate current window size and update max_length
            max_length = max(max_length, right - left + 1)

        return max_length
