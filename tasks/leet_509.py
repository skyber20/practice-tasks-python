class Solution:
    def fib(self, n: int) -> int:
        if n <= 1:
            return n
        return self.fib(n-2) + self.fib(n - 1)

    def fib2(self, n: int) -> int:
        a, b = 0, 1

        for i in range(n):
            a, b = b, a + b

        return a
