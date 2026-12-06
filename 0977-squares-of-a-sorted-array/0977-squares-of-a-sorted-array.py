class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        neg = []
        pos = []

        # Step 1: Split negative and non-negative elements
        for num in nums:
            if num<0:
                neg.append(num)
            else:
                pos.append(num)
        i=0
        j=0
        id=0

        n = len(neg)
        m = len(pos)
        res = [0] * (n + m) #new array for store merge array of size addition of neg and pos array

        # Step 2: Square negative elements
        for i in range(n):
            neg[i]=neg[i]*neg[i]
        
        # Step 2: Square positive elements
        for i in range(m):
            pos[i]=pos[i]*pos[i]

        # Square the negative array to Reverse for make ascending order
        neg.reverse()

        i=0
        j=0

        # Merge both sorted arrays
        while i < n and j < m:
            if neg[i] <= pos[j]:
                res[id] = neg[i]
                id += 1
                i += 1
            else:
                res[id] = pos[j]
                id += 1
                j += 1

        # Add remaining negative elements
        while i < n:
            res[id] = neg[i]
            id += 1
            i += 1

        # Add remaining positive elements
        while j < m:
            res[id] = pos[j]
            id += 1
            j += 1

        return res