class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        fstr = strs[0]
        prefixes = []
        for i in range(len(fstr)+1):
            prefixes.append(fstr[0:i])
        
        for j in range(len(prefixes)):
            if not all(word.startswith(prefixes[j]) for word in strs) and j == 0:
                return ""
            elif not all(word.startswith(prefixes[j]) for word in strs):
                return prefixes[j-1]
        print(str(j))
        return fstr
                
        
        