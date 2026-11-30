class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        l=0
        r=len(numbers)-1
        total= numbers[l]+numbers[r]
        while l<=r and total!=target:
            if total<target:
                l+=1
            else:
                r-=1
            total= numbers[l]+numbers[r]

        return [l+1,r+1]
