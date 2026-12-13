#time complexity log(min(m,n))
# here we did binary search of whatever shortest list 
#difficulty level = Hard , leetcode no 4
# it took me 4 hours to understand it 
# first i did brute force meathod of time complexity= O((m+n)log(m+n)) 
#my 1 take brute force- below the main code


class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        A,B= nums1,nums2
        total= len(A)+len(B)
        half= total//2
        if len(A)>len(B):
            A,B=B,A
        l,r=0,len(A)-1
        while True:
            i=(r+l)//2 #a
            j=half-i-2 #b
            
            aleft=A[i] if i>=0 else float("-infinity")
            aright=A[i+1] if (i+1) < len(A) else float("+infinity")
            bleft=B[j] if j>=0 else float("-infinity")
            bright=B[j+1] if (j+1) < len(B) else float("+infinity")

            if aleft<=bright and bleft<=aright:
                if total%2:
                    return min(aright,bright)
                else:
                    return (max(aleft,bleft)+min(bright,aright))/2
            elif aleft>bright:
                r=i-1
            else:
                l=i+1



#brute force take 1st try
"""class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        list3=[]
        list3.extend(nums1)
        list3.extend(nums2)
        list3.sort()
        x=len(list3)
        if x % 2== 0:
            return ((list3[(x // 2) - 1]) / 2) + (list3[x // 2] / 2)
        else:
            return list3[int(x/2)]"""