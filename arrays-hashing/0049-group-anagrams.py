class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramGroups = {}

        for string in strs:
            sortedStr = ''.join(sorted(string))
            if sortedStr in anagramGroups:
                anagramGroups[sortedStr].append(string)
            else:
                anagramGroups[sortedStr] = [string]
        
        result = []
        for group in anagramGroups.values():
            result.append(group)
        return result