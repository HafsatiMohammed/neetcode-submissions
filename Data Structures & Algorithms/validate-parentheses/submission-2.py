class Solution:
    def isValid(self, s: str) -> bool:
        dict_par = { '}':'{', ']':'[' ,')':'('}
        list_par = []
        for i in s:
            if i in ['{', '[', '(']:
                list_par.append(i)
            elif i in [']', '}', ')']:
                if len(list_par)==0 :
                    return False
                last = list_par[-1]
                if dict_par[i] == last:
                    list_par.pop()
                else:
                    return False
            else:
                pass
        
        return len(list_par)==0     

        