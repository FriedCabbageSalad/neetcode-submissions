class Solution:
    def getSum(self, a: int, b: int) -> int:
        res = 0
        carry = 0

        for i in range(32):
            a_curr = (a >> i) & 1
            b_curr = (b >> i) & 1
            sum_curr = a_curr ^ b_curr ^ carry
            carry = (a_curr & b_curr) | (carry & (a_curr ^ b_curr))

            if sum_curr == 1:
                res = res | (1 << i)

            if res > 0x7FFFFFFF:
                res = ~(res ^ 0xFFFFFFFF)
            
        return res

            