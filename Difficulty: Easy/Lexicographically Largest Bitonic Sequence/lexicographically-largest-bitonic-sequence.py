class Solution:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:
        max_side = r - l + 1

        # Need at least 2 elements on the left (including peak), so right_len <= n - 1
        right_len = min(max_side, n - 1)
        left_len = n + 1 - right_len

        if left_len < 2 or left_len > max_side:
            return [-1]

        ans = []

        # Strictly increasing part ending at r (length = left_len)
        start_left = r - left_len + 1
        for x in range(start_left, r + 1):
            ans.append(x)

        # Strictly decreasing part starting after r (remaining length = right_len - 1)
        for x in range(r - 1, r - right_len, -1):
            ans.append(x)

        return ans