class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)==len(t):
            sdic={}
            tdic={}
            for i in range(len(s)):
                if s[i] in sdic:
                    sdic[s[i]]+=1
                else:
                    sdic[s[i]]=+1
                
                if t[i] in tdic:
                    tdic[t[i]]+=1
                else:
                    tdic[t[i]]=+1
            if sdic==tdic:
                return True
            else:
                return False    


        else:
            return False    