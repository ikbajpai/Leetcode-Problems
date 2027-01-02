class Solution:
    def secondHighest(self, s: str) -> int:
        largest = second = -1
        for ch in s:
            if ch.isdigit():
                digit = ord(ch) - 48
                if digit > largest:
                    second = largest
                    largest = digit
                elif largest > digit > second:
                    second = digit
        return second
