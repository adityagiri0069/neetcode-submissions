class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        result = []

        for i in nums:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1
        sorted_freq = sorted(freq.items(), key = lambda x: x[1], reverse=True)
        for j in range(k):
            result.append(sorted_freq[j][0])
    
        return result