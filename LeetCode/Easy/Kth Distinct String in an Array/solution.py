class Solution(object):
    def kthDistinct(self, arr, k):
        l1=[]
        for i in arr:
            if arr.count(i)==1:
                l1.append(i)
        if len(l1)<k:
            return ""
        else:
            return l1[k-1]

        