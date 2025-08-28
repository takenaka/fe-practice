"""
二分探索アルゴリズム
基本情報技術者試験（FE）科目B試験対策用

問題例：
ソート済み配列から指定した値を効率的に探索するプログラムを作成する
"""

import sys
import os
# 新しい構成でのutils パスの調整
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.timer import timer


@timer
def binary_search(arr, target):
    """
    二分探索で配列から目標値を探す（反復版）

    Args:
        arr (list): ソート済みの配列
        target: 探索する値

    Returns:
        int: 見つかった場合のインデックス、見つからなかった場合は-1
    """
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


@timer
def binary_search_recursive(arr, target, left=0, right=None):
    """
    二分探索で配列から目標値を探す（再帰版）

    Args:
        arr (list): ソート済みの配列
        target: 探索する値
        left (int): 探索範囲の左端
        right (int): 探索範囲の右端

    Returns:
        int: 見つかった場合のインデックス、見つからなかった場合は-1
    """
    if right is None:
        right = len(arr) - 1

    if left > right:
        return -1

    mid = (left + right) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)


@timer
def find_insert_position(arr, target):
    """
    ソート済み配列で、目標値を挿入すべき位置を探す

    Args:
        arr (list): ソート済みの配列
        target: 挿入したい値

    Returns:
        int: 挿入すべき位置のインデックス
    """
    left = 0
    right = len(arr)

    while left < right:
        mid = (left + right) // 2

        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid

    return left


def test_binary_search():
    """テストケース"""
    print("=== 二分探索のテスト ===")

    # テストデータ（ソート済み）
    test_array = [5, 11, 12, 22, 25, 34, 64, 90]

    # 基本的な探索テスト
    target = 22
    index1 = binary_search(test_array, target)
    index2 = binary_search_recursive(test_array, target)

    print(f"配列: {test_array}")
    print(f"探索値: {target}")
    print(f"反復版の結果: {index1}")
    print(f"再帰版の結果: {index2}")

    # 存在しない値の探索テスト
    target = 30
    index = binary_search(test_array, target)
    insert_pos = find_insert_position(test_array, target)

    print(f"探索値: {target}, 見つかった位置: {index}")
    print(f"挿入位置: {insert_pos}")

    # 挿入位置のテスト
    targets_to_insert = [1, 15, 100]
    for val in targets_to_insert:
        pos = find_insert_position(test_array, val)
        print(f"値 {val} の挿入位置: {pos}")


if __name__ == "__main__":
    test_binary_search()
