import heapq 
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_dict = Counter(nums)
        return [num for num, _ in heapq.nlargest(k, freq_dict.items(), key=lambda x:x[1])]
        # heap = []

        # for num, freq in freq_dict.items():
        #     heapq.heappush(heap, (freq, num))

        #     if len(heap) > k:
        #         heapq.heappop(heap)
        
        # return [num for freq, num in heap]

