class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        all_words = {}
        for i in strs:
            ltrs = [0]*26
            for ltr in i:
                ltrs[ord(ltr) - ord('a')] += 1
            ltrs = tuple(ltrs)
            if ltrs not in all_words:
                all_words[ltrs] = [i]
            else:
                all_words[ltrs].append(i)
        return list(all_words.values())