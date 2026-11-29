class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap: dict[int, int] = {}

        for num in nums:
            if num in hashmap:
                hashmap[num] += 1
            else:
                hashmap[num] = 1

        reverso = [(v, k) for k, v in hashmap.items()]
        reverso.sort(reverse=True)

        output = []
        i = 0
        while len(output) != k:
            output.append(reverso[i][1])
            i += 1

        return output


