from collections import Counter

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        hand.sort()
        counter = Counter(hand) # calculate counts of each number in a dict implementation, maintains sorted order
        hand_set = list(counter) # unique set of elements that is promised to be returned in sorted order

        for i in range(len(hand_set)):
            while counter[hand_set[i]] > 0: # if there is count left, it has to be part of another sequence
                for j in range(groupSize):
                    if i + j < len(hand_set):
                        if j + 1 < groupSize and i + j + 1 < len(hand_set):
                            if hand_set[i + j] + 1 != hand_set[i + j + 1]:
                                return False # next number is not increasing by 1

                        if counter[hand_set[i + j]] > 0:
                            counter[hand_set[i + j]] -= 1
                        else:
                            return False # not enough card quantity to complete groupSize
                    else:
                        return False # not enough cards in hand_set to complete groupSize

        return True

        