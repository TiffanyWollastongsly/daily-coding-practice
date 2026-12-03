"""Day 3: Prime Numbers（素数判断）

判断一个整数是否为素数，并用埃拉托斯特尼筛法列出指定范围内的全部素数。

素数定义：大于 1，且只有 1 和自身两个正因数的自然数。
"""

import math


def is_prime(n: int) -> bool:
    """判断 n 是否为素数。

    小于 2 的数不是素数；否则只需试除到 sqrt(n) 即可：
    若 n 有大于 sqrt(n) 的因数，则必有小于 sqrt(n) 的对应因数。
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limit = math.isqrt(n)
    for d in range(3, limit + 1, 2):
        if n % d == 0:
            return False
    return True


def primes_up_to(limit: int) -> list[int]:
    """用埃拉托斯特尼筛法返回所有 <= limit 的素数。"""
    if limit < 2:
        return []
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for p in range(2, math.isqrt(limit) + 1):
        if sieve[p]:
            for multiple in range(p * p, limit + 1, p):
                sieve[multiple] = False
    return [n for n, flag in enumerate(sieve) if flag]


if __name__ == "__main__":
    # 自测
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(17) is True
    assert is_prime(97) is True
    assert is_prime(1) is False
    assert is_prime(0) is False
    assert is_prime(-7) is False
    assert is_prime(4) is False
    assert is_prime(15) is False
    assert is_prime(100) is False
    assert primes_up_to(1) == []
    assert primes_up_to(10) == [2, 3, 5, 7]
    assert primes_up_to(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    print("All tests passed.")

    for n in [2, 7, 15, 29, 100]:
        print(f"{n} is prime: {is_prime(n)}")
    print("Primes up to 30:", primes_up_to(30))
