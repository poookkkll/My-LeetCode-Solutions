class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows==1:
            return s
        string = ""
        max = len(s)
        maxgap = (numRows-1)*2
        for itr in range(numRows):
            odd = True
            string += s[itr] if len(s)>=itr+1 else ""
            next = maxgap-(itr*2)
            index = 0
            while (max-itr) > index and len(string)!=len(s):
                if itr == 0 or itr == numRows-1:
                    try:
                        string += s[index+itr+maxgap]
                    except IndexError:
                        break
                    finally:
                        index += maxgap
                elif odd == True:
                    try:
                        string += s[index+itr+next]
                    except IndexError:
                        break
                    finally:
                        index += next
                else:
                    try:
                        string += s[index+itr+(2*itr)]
                    except IndexError:
                        break
                    finally:
                        index += 2*itr
                odd = not(odd)
        return string