class KthLargest:
    k = 0
    nums = [int]
    klist = [int]

    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.nums = nums
        self.klist = [-1000] * k
        self.build_k_list()

    def build_k_list(self):
        for num in self.nums:
            self.compare_and_replace(num)

    def compare_and_replace(self, num):
        if num > self.klist[0]:
            self.klist[0] = num
            self.adjust_k()

    def add(self, val: int) -> int:
        self.nums.append(val)
        self.compare_and_replace(val)
        return self.klist[0]

    def adjust_k(self):
        for i in range(self.k - 1):
            if self.klist[i] > self.klist[i + 1]:
                swap_temp = self.klist[i + 1]
                self.klist[i + 1] = self.klist[i]
                self.klist[i] = swap_temp
            else:
                break
