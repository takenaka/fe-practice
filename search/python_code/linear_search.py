"""
線形探索アルゴリズム
基本情報技術者試験（FE）科目B試験対策用

問題例：
配列から指定した値を探索し、その位置を返すプログラムを作成する
"""

import sys
import os
# 新しい構成でのutils パスの調整
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.timer import timer


@timer
def linear_search(arr, target):
    """
    線形探索で配列から目標値を探す

    Args:
        arr (list): 探索対象の配列
        target: 探索する値

    Returns:
        int: 見つかった場合のインデックス、見つからなかった場合は-1
    """
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


@timer
def find_max_value(arr):
    """
    線形探索で配列の最大値を求める

    Args:
        arr (list): 数値の配列

    Returns:
        tuple: (最大値, そのインデックス)
    """
    if not arr:
        return None, -1

    max_value = arr[0]
    max_index = 0

    for i in range(1, len(arr)):
        if arr[i] > max_value:
            max_value = arr[i]
            max_index = i

    return max_value, max_index


@timer
def find_min_value(arr):
    """
    線形探索で配列の最小値を求める

    Args:
        arr (list): 数値の配列

    Returns:
        tuple: (最小値, そのインデックス)
    """
    if not arr:
        return None, -1

    min_value = arr[0]
    min_index = 0

    for i in range(1, len(arr)):
        if arr[i] < min_value:
            min_value = arr[i]
            min_index = i

    return min_value, min_index


def test_linear_search():
    """テストケース"""
    print("=== 線形探索のテスト ===")

    # テストデータ
    test_array = [64, 34, 25, 12, 22, 11, 90, 5]

    # 基本的な探索テスト
    target = 22
    index = linear_search(test_array, target)
    print(f"配列: {test_array}")
    print(f"探索値: {target}, 見つかった位置: {index}")

    # 存在しない値の探索テスト
    target = 100
    index = linear_search(test_array, target)
    print(f"探索値: {target}, 見つかった位置: {index}")

    # 最大値・最小値の探索
    max_val, max_idx = find_max_value(test_array)
    min_val, min_idx = find_min_value(test_array)

    print(f"最大値: {max_val} (位置: {max_idx})")
    print(f"最小値: {min_val} (位置: {min_idx})")


if __name__ == "__main__":
    test_linear_search()
