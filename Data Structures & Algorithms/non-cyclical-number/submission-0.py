class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        while True:
            int_string = str(n)
            sum = 0

            for char in int_string:
                sum += (int(char))**2
            
            if sum == 1:
                return True
            else:
                if sum in seen:
                    return False
                seen.add(sum)
                n = sum
