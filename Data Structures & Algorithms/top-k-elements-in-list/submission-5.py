from _heapq import heapify
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_dict = defaultdict(int)
        heap = []
        for num in nums:
            freq_dict[num] += 1

        for num, freq in freq_dict.items():
            heap.append((-freq, num))
        
        heapify(heap)
        op = []

        for i in range(k):
            val = heapq.heappop(heap)
            op.append(val[1])
        return op


