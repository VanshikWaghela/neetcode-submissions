class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        s_nums = sorted(nums)
        result =[]
        for i in range(len(nums)-2):
            if i > 0 and s_nums[i] == s_nums[i-1]:
                continue
            k=len(nums)-1
            j=i+1
            while(j<k):
                if s_nums[i]+s_nums[j]+s_nums[k]==0:
                    result.append([s_nums[i],s_nums[j],s_nums[k]])
                    j+=1
                    k-=1
                    while (j<k) and s_nums[j] == s_nums[j-1]:
                        j+=1

                    while(j<k) and s_nums[k] == s_nums[k+1]:
                        k-=1
                        
                    
                
                elif s_nums[i]+ s_nums[j] + s_nums[k] > 0:
                    k -=1

                elif s_nums[i] + s_nums[j] + s_nums[k] <0:
                    j+=1
        return result
