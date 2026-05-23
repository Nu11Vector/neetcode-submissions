class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        arr = []
        position = [0] * len(temperatures)
        for i in range(len(temperatures)):
            while arr and temperatures[i] > temperatures[arr[-1]]:
                prev = arr.pop()
                position[prev] = i - prev
            arr.append(i)
        return position