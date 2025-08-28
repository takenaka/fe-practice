"""
フィボナッチ数列の計算
基本情報技術者試験（FE）科目B試験対策用

問題例：
フィボナッチ数列のn番目の値を効率的に計算するプログラムを作成する
"""

import sys
import os
# 新しい構成でのutils パスの調整
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.timer import timer


@timer
def fibonacci_recursive(n):
    """
    再帰を使用したフィボナッチ数列の計算

    Args:
        n (int): 求めたい項数

    Returns:
        int: n番目のフィボナッチ数

    Time Complexity: O(2^n) - 非効率
    """
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


@timer
def fibonacci_iterative(n):
    """
    反復を使用したフィボナッチ数列の計算

    Args:
        n (int): 求めたい項数

    Returns:
        int: n番目のフィボナッチ数

    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if n <= 0:
        return 0
    elif n == 1:
        return 1

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b

    return b


@timer
def fibonacci_memoization(n, memo=None):
    """
    メモ化を使用したフィボナッチ数列の計算

    Args:
        n (int): 求めたい項数
        memo (dict): メモ化用辞書

    Returns:
        int: n番目のフィボナッチ数

    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if memo is None:
        memo = {}

    if n in memo:
        return memo[n]

    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        memo[n] = fibonacci_memoization(n - 1, memo) + fibonacci_memoization(n - 2, memo)
        return memo[n]


def fibonacci_sequence(n):
    """
    フィボナッチ数列をn項まで生成

    Args:
        n (int): 生成する項数

    Returns:
        list: フィボナッチ数列のリスト
    """
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]

    sequence = [0, 1]
    for i in range(2, n):
        sequence.append(sequence[i-1] + sequence[i-2])

    return sequence


def find_fibonacci_sum(n):
    """
    フィボナッチ数列のn項目までの合計を計算

    Args:
        n (int): 項数

    Returns:
        int: 合計値
    """
    if n <= 0:
        return 0

    total = 0
    a, b = 0, 1

    for i in range(n):
        if i == 0:
            total += a
        else:
            total += b
            a, b = b, a + b

    return total


def test_fibonacci():
    """テストケース"""
    print("=== フィボナッチ数列のテスト ===")

    n = 10

    # 各手法での計算
    print(f"n = {n} の場合:")

    result_iter = fibonacci_iterative(n)
    print(f"反復法: {result_iter}")

    result_memo = fibonacci_memoization(n)
    print(f"メモ化法: {result_memo}")

    # 小さい値で再帰法もテスト
    if n <= 30:  # 再帰法は遅いので小さい値のみ
        result_rec = fibonacci_recursive(n)
        print(f"再帰法: {result_rec}")

    # フィボナッチ数列の表示
    print(f"\nフィボナッチ数列（最初の{n}項）:")
    sequence = fibonacci_sequence(n)
    print(sequence)

    # 合計の計算
    total = find_fibonacci_sum(n)
    print(f"最初の{n}項の合計: {total}")

    # 性能比較（大きな値で）
    print("\n=== 性能比較（n=35） ===")
    large_n = 35

    # 反復法
    fibonacci_iterative(large_n)

    # メモ化法
    fibonacci_memoization(large_n)

    print("※再帰法は時間がかかるため省略")


if __name__ == "__main__":
    test_fibonacci()
