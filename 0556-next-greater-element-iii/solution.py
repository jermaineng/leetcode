class Solution:
    def nextGreaterElement(self, n: int) -> int:
        digits = list(str(n))
        k = len(digits)

        i = k - 2
        while i >= 0 and digits[i] >= digits[i + 1]:
            i -= 1

        if i < 0:
            return -1

        j = k - 1
        while j >= 0 and digits[j] <= digits[i]:
            j -= 1

        digits[i], digits[j] = digits[j], digits[i]
        digits[i + 1:] = reversed(digits[i + 1:])
        
        ans = int("".join(digits))

        return ans if ans < 2**31 else -1

# find latest digit that is smaller than the digit after it and swap with digit that is smallest bigger digit after it
# reverse portion after that latest digit (its descending seq so reversed gives next smallest bigger number)
# eg. 21376 swap -> 21673 reverse -> 21637
