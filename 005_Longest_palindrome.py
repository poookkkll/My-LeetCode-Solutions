class Solution:
    def longestPalindrome(self, s: str) -> str:
       palindrome=""
       maxlen=0
       for i in range(len(s)):
        #for odd palindrome
        l,r=i,i
        while (l>=0) and (r<len(s)) and s[l]==s[r]:
            if (r-l+1) > maxlen:
                palindrome = s[l:r+1]
                maxlen = len(palindrome)
            l-=1
            r+=1
            
        #for even palindrome
        l,r=i,i+1
        while (l>=0) and (r<len(s)) and s[l]==s[r]:
            if (r-l+1) > maxlen:
                palindrome = s[l:r+1]
                maxlen = len(palindrome)
            l-=1
            r+=1
       return palindrome