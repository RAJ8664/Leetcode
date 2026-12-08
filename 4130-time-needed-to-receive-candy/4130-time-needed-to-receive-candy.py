class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        count = 0

        numChildren += 1 
        numChildren = numChildren - 8
        if numAdults >= 4:
            numAdults = numAdults - 4
        else:
            numChildren -= 4 - numAdults
            numAdults = 0

        while numChildren > 0:
            numChildren = numChildren - 8
            
            if numAdults >= 4:
                numAdults -= 4
            else:
                numChildren -= 4 - numAdults
                numAdults = 0
            
            count += 5

        return count
        