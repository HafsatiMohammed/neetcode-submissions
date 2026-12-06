class Solution:
    


    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict_sorted = {}
        Output = []
        for L in strs:
     
            if ''.join(sorted(L)) in dict_sorted:
                index = dict_sorted[''.join(sorted(L))]

                Output[index].append(L)
            else:
                 dict_sorted[''.join(sorted(L))] = len(Output)
                 Output.append([L])
        return Output      
            
