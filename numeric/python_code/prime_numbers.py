"""
素数判定・エラトステネスの篩
基本情報技術者試験（FE）科目B試験対策用

問題例：
指定された数が素数かどうかを判定し、指定範囲内の素数を効率的に求めるプログラムを作成する
"""

import sys
import os
import math
# 新しい構成でのutils パスの調整
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.timer import timer


@timer
def is_prime_basic(n):
    """
    基本的な素数判定

    Args:
        n (int): 判定したい数

    Returns:
        bool: 素数の場合True、そうでなければFalse

    Time Complexity: O(n)
    """
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


@timer
def is_prime_optimized(n):
    """
    最適化された素数判定

    Args:
        n (int): 判定したい数

    Returns:
        bool: 素数の場合True、そうでなければFalse

    Time Complexity: O(√n)
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    # √nまでの奇数のみをチェック
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False

    return True


@timer
def sieve_of_eratosthenes(n):
    """
    エラトステネスの篩で指定範囲内のすべての素数を求める

    Args:
        n (int): 上限値

    Returns:
        list: n以下の素数のリスト

    Time Complexity: O(n log log n)
    """
    if n < 2:
        return []

    # 初期化：すべてを素数候補とする
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False

    for i in range(2, int(math.sqrt(n)) + 1):
        if is_prime[i]:
            # iの倍数をすべて合成数としてマーク
            for j in range(i * i, n + 1, i):
                is_prime[j] = False

    # 素数のリストを作成
    primes = [i for i in range(2, n + 1) if is_prime[i]]
    return primes


def find_prime_factors(n):
    """
    素因数分解

    Args:
        n (int): 素因数分解したい数

    Returns:
        list: 素因数のリスト
    """
    if n < 2:
        return []

    factors = []
    d = 2

    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1

    if n > 1:
        factors.append(n)

    return factors


def count_primes_up_to(n):
    """
    n以下の素数の個数を数える

    Args:
        n (int): 上限値

    Returns:
        int: 素数の個数
    """
    if n < 2:
        return 0

    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False

    for i in range(2, int(math.sqrt(n)) + 1):
        if is_prime[i]:
            for j in range(i * i, n + 1, i):
                is_prime[j] = False

    return sum(is_prime)


def find_twin_primes(n):
    """
    n以下の双子素数を見つける
    双子素数：差が2である2つの素数のペア（例：(3,5), (5,7), (11,13)）

    Args:
        n (int): 上限値

    Returns:
        list: 双子素数のペアのリスト
    """
    primes = sieve_of_eratosthenes(n)
    twin_primes = []

    for i in range(len(primes) - 1):
        if primes[i + 1] - primes[i] == 2:
            twin_primes.append((primes[i], primes[i + 1]))

    return twin_primes


def test_prime_numbers():
    """テストケース"""
    print("=== 素数判定・エラトステネスの篩のテスト ===")

    # 素数判定のテスト
    test_numbers = [2, 3, 4, 17, 25, 29, 97, 100, 101]

    print("素数判定結果:")
    for num in test_numbers:
        basic_result = is_prime_basic(num)
        optimized_result = is_prime_optimized(num)
        print(f"{num}: 基本版={basic_result}, 最適版={optimized_result}")

    # エラトステネスの篩のテスト
    print(f"\n100以下の素数:")
    primes_100 = sieve_of_eratosthenes(100)
    print(primes_100)
    print(f"個数: {len(primes_100)}")

    # 素因数分解のテスト
    print(f"\n素因数分解:")
    test_factors = [12, 60, 100, 97]
    for num in test_factors:
        factors = find_prime_factors(num)
        print(f"{num} = {' × '.join(map(str, factors))}")

    # 双子素数のテスト
    print(f"\n100以下の双子素数:")
    twins = find_twin_primes(100)
    for pair in twins:
        print(f"({pair[0]}, {pair[1]})")

    # 性能比較
    print(f"\n=== 性能比較（1000以下の素数） ===")
    sieve_of_eratosthenes(1000)

    print(f"\n大きな数の素数判定（性能比較）:")
    large_num = 982451653  # 大きな素数
    is_prime_optimized(large_num)


if __name__ == "__main__":
    test_prime_numbers()
