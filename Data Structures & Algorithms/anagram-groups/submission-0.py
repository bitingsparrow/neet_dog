class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = []

        # sort each item internally
        internally_sorted = []
        for i, s in enumerate(strs):
            tmp = list(s)
            tmp.sort()
            internally_sorted.append((i, tmp))

        # sort items in the array
        internally_sorted.sort(key=lambda x: x[1])

        # iterate and add to running list until the next item is not the same as the current
        i = 0
        while i < len(internally_sorted):
            short_list = [strs[internally_sorted[i][0]]]
            while i + 1 < len(internally_sorted) and internally_sorted[i][1] == internally_sorted[i + 1][1]:
                short_list.append(strs[internally_sorted[i + 1][0]])
                i += 1
            anagrams.append(short_list)
            i += 1

        return anagrams
