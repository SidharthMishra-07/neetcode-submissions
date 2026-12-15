class Solution:
    def minWindow(self, s: str, t: str) -> str:
        s_hm={}
        t_hm={}
        l=0
        reslen = float('inf')
        res = [-1, -1]
        ans=""

        for r in range(len(t)):
            t_hm[t[r]] = t_hm.get(t[r], 0) + 1
            
        have = 0        #matched characters
        need = len(t_hm)   #total characters that needs to be matched

        for r in range(len(s)):
            s_hm[s[r]] = s_hm.get(s[r], 0) + 1

            if s[r] in t_hm and s_hm[s[r]] == t_hm[s[r]]:
                have+=1

            while have == need:
                if r-l+1 < reslen:
                    res = [l, r]
                    reslen = r-l+1

                s_hm[s[l]]-=1

                if s[l] in t_hm and s_hm[s[l]] < t_hm[s[l]]:
                    have -= 1
                l+=1
        
        if reslen != float('inf'):
            ans = s[res[0] : res[1]+1]
        return ans