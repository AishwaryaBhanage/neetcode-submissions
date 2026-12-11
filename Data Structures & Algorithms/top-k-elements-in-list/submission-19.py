class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        #hahsmap and sorting - Brute 
        # count = {}

        # for num in nums:
        #     count[num] = count.get(num, 0) + 1

        # arr = []
        # for num, cnt in count.items():
        #     arr.append([cnt, num])

        # arr.sort()

        # res = []
        # while len(res) < k:
        #     res.append(arr.pop()[1])

        # return res

        # Optimised - using min Heap

        count = {}
        for num in nums:
            count[num] = count.get(num , 0) + 1

        heap = []
        for num, cnt in count.items():
            heapq.heappush(heap, (cnt, num))
            if len(heap) > k:
                heapq.heappop(heap)

        res = []

        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        return res

































        # hashtab = {}
        # freq = [[] for i in range(len(nums)+1)]

        # for i in nums:
        #     hashtab[i] = hashtab.get(i, 0) + 1

        # for n,i in hashtab.items():
        #     freq[i].append(n)

        # res = []
        # for i in range(len(freq)-1, 0, -1):
        #     for n in freq[i]:
        #         res.append(n)
        #         if len(res) == k:
        #             return res



        # dictt = {} 
        # lst = []

        # # for n in nums:
        # #     dictt[n] = 1 + dictt.get(n,1)

        # for i in nums:
        #     if i in dictt:
        #         dictt[i] += 1
        #     else:
        #         dictt[i] = 1

        # sort_dic = dict(sorted(dictt.items(), key=lambda x:x[1], reverse = True)[:k])

        # return (list(sort_dic.keys()))

        