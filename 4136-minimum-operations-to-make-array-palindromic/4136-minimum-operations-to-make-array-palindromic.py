class Solution:
    def minOperations(self, nums):
        n = len(nums)

        dict1, visited, dict2 = {}, set(), defaultdict(int)

        def find(x):
            if x not in dict1:
                return x 
            else:
                if x != dict1[x]:
                    dict1[x] = find(dict1[x])
                return dict1[x]

        def union(x,y):
            a, b = find(x), find(y)

            if a != b:
                dict1[b] = a 

        i, j = 0, n-1

        while i <= j:
            if nums[i] == nums[j]:
                i += 1 
                j -= 1 
            else:
                union(nums[i],nums[j])
                visited.add(nums[i])
                visited.add(nums[j])
                i += 1 
                j -= 1 


        for v in visited:
            dict2[find(v)] += 1 

        total = 0 

        for key,val in dict2.items():
            total += val-1 

        return total        