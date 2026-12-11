class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        #Brute
        # res  = defaultdict(list)
        # for s in strs:
        #     sorteds = ''.join(sorted(s))
        #     res[sorteds].append(s)
        # return list(res.values())

        #Optimised
        res = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for ch in s: 
                count[ord(ch) - ord('a')] += 1
            res[tuple(count)].append(s)
        return list(res.values())

      


