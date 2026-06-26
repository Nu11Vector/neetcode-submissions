class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        satisfied = 0

        # Customers already satisfied
        for i in range(len(customers)):
            if grumpy[i] == 0:
                satisfied += customers[i]

        # Extra satisfied in the first window
        extra = 0
        for i in range(minutes):
            if grumpy[i]:
                extra += customers[i]

        best = extra

        # Slide the window
        for i in range(minutes, len(customers)):
            if grumpy[i - minutes]:
                extra -= customers[i - minutes]

            if grumpy[i]:
                extra += customers[i]

            best = max(best, extra)

        return satisfied + best
