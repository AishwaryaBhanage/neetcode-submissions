class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

       # Brute

        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                if nums[i] == nums[j]:
                    return True
        return False


    #    # optimised 
    #     sett = set()

    #     for i in nums:
    #         if i in sett:
    #             return True
    #         sett.add(i)

    #     return False



        

        