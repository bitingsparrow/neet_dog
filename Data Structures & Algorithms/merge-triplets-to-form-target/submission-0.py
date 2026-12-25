class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        match_pointers: list[int] = [-1] * 3

        for i in range(len(triplets)):
            if -1 in match_pointers: # early exit optimization if all pointers are found
                # match on first element of target
                if (match_pointers[0] is -1
                        and triplets[i][0] == target[0]
                        and triplets[i][1] <= target[1]
                        and triplets[i][2] <= target[2]):
                    match_pointers[0] = i
                # match on second element of target
                if (match_pointers[1] is -1
                        and triplets[i][0] <= target[0]
                        and triplets[i][1] == target[1]
                        and triplets[i][2] <= target[2]):
                    match_pointers[1] = i
                # match on third element of target
                if (match_pointers[2] is -1
                        and triplets[i][0] <= target[0]
                        and triplets[i][1] <= target[1]
                        and triplets[i][2] == target[2]):
                    match_pointers[2] = i
            else:
                return True

            # last element in triplets matches and pointers updated but loop has exited
            if -1 not in match_pointers:
                return True

        return False
