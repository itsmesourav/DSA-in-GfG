
class Solution:
    def minTime(self, times: list[int]) -> int:
        times.sort()
        n = len(times)
        total = 0

        while n > 3:
            # Strategy 1: Two fastest people help the two slowest
            option1 = times[0] + 2 * times[1] + times[n - 1]

            # Strategy 2: Fastest person escorts each slow person
            option2 = 2 * times[0] + times[n - 2] + times[n - 1]

            total += min(option1, option2)
            n -= 2

        # Handle the remaining people
        if n == 3:
            total += times[0] + times[1] + times[2]
        elif n == 2:
            total += times[1]
        elif n == 1:
            total += times[0]

        return total
