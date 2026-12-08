class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        #Optimised  - hashmap
        if len(s) != len(t):
            return False
        
        cnts, cntt = {}, {}

        for i in range(len(s)):
            cnts[s[i]] = cnts.get(s[i], 0) + 1
            cntt[t[i]] = cntt.get(t[i], 0) + 1

        for val in s:
            if cnts[val] != cntt.get(val, 0): 
                return False
        return True



        # brute
        # if len(s) != len(t):
        #     return False
        # return sorted(s) == sorted(t)
        
    























        



        # count = {}

        # for i in range(len(s)):
        #     count[s[i]] = count.get(s[i],0) + 1
        #     count[t[i]] = count.get(t[i],0) - 1
        
        # for v in count.values():
        #     if v != 0:
        #         return False
        
        # return True






        