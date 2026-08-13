class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)

        sorted_freq_dict = {item: count for item, count in counts.most_common()}

        return list(sorted_freq_dict.keys())[:k]