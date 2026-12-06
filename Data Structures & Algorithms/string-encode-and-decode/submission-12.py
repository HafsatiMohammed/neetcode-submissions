


class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs)>0:
            str_in_list = str(len(strs[0])) +'#'+strs[0]
            for string_value in strs[1:]:
                str_in_list = str_in_list + str(len(string_value)) + "#" + string_value
       
        else :
            str_in_list = '0#'
        if strs == []:
            str_in_list = '-1#'
        print(str_in_list)
        return str_in_list
         

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        if s == '-1#':
            return res
        
        while i < len(s):
            j=i
            while s[j] != '#':
                j+=1

            length_str = int(s[i:j])
            res.append(s[j+1:j+length_str+1])
            i = j+length_str+1
        return res





