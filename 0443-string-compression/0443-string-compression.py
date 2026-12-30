class Solution(object):
    def compress(self, chars):

        s = ""
        i=0
        while i < len(chars):
            p = 1
            c = chars[i]

            while i+1 < len(chars) and chars[i] == chars[i + 1]:
                p += 1
                i += 1
            if p == 1:
                s = s + c
            else:
                s = s + c + str(p)
            i += 1
        chars[:] = list(s)
        
        return len(chars)

                    
