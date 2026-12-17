class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        return self.get_perm(deque(nums))

    def get_perm(self, incoming_dq: deque[int]) -> list[list[int]]:
        if not incoming_dq:
            return [[]]

        candidate_deque = incoming_dq.copy()
        perm_list_main = []

        for i in range (len(candidate_deque)):
            candidate = candidate_deque.popleft()

            perm_lists = self.get_perm(candidate_deque)
            for perm in perm_lists:
                perm.append(candidate)
                perm_list_main.append(perm)

            candidate_deque.append(candidate)

        return perm_list_main
