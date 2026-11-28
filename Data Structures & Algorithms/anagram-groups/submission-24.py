class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = defaultdict(list)

        def word_count(word):
            key = [0] * 26
            for char in word:
                key[ord(char)-ord('a')]+=1
            return key

        for word in strs:
            key = tuple(word_count(word))
            map[key].append(word)
        
        return [word for key,word in map.items()]