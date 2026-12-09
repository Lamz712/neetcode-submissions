class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        #nums = int(input())
        #val = input("Value to remove: ")

        i = 0
        k = 0 # our 2 indexes and pointers

        for i in range(len(nums)): # goes through every item in the list
            if nums[i] != val: # checks if the element is equal to the one I am trying to delete
                nums[k] = nums[i] # it places it where k is
                k += 1
            
        # the other items get discarted
        # "k =", k, "nums =", nums

        return k
        
