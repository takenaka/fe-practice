"""
クイックソートアルゴリズム
基本情報技術者試験（FE）科目B試験対策用

問題例：
配列をクイックソートで効率的に並び替えるプログラムを作成する
"""

import sys
import os
# 新しい構成でのutils パスの調整
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.timer import timer


@timer
def quick_sort(arr):
    """
    クイックソートで配列を昇順に並び替える

    Args:
        arr (list): 並び替え対象の配列

    Returns:
        list: ソートされた配列

    Time Complexity: 平均 O(n log n), 最悪 O(n^2)
    Space Complexity: O(log n)
    """
    if len(arr) <= 1:
        return arr

    # ピボットを選択（ここでは中央の要素を選択）
    pivot = arr[len(arr) // 2]

    # ピボットより小さい要素、等しい要素、大きい要素に分割
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    # 再帰的にソートして結合
    return quick_sort(left) + middle + quick_sort(right)


def quick_sort_inplace(arr, low=0, high=None):
    """
    インプレースクイックソート（元の配列を変更）

    Args:
        arr (list): 並び替え対象の配列
        low (int): ソート範囲の開始インデックス
        high (int): ソート範囲の終了インデックス
    """
    if high is None:
        high = len(arr) - 1

    if low < high:
        # パーティション操作を実行
        pi = partition(arr, low, high)

        # ピボットの左側と右側を再帰的にソート
        quick_sort_inplace(arr, low, pi - 1)
        quick_sort_inplace(arr, pi + 1, high)


def partition(arr, low, high):
    """
    配列をパーティションに分割する

    Args:
        arr (list): 配列
        low (int): 開始インデックス
        high (int): 終了インデックス

    Returns:
        int: ピボットの最終位置
    """
    # 最後の要素をピボットとして選択
    pivot = arr[high]

    # より小さい要素のインデックス
    i = low - 1

    for j in range(low, high):
        # 現在の要素がピボット以下の場合
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    # ピボットを正しい位置に配置
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


@timer
def quick_sort_with_steps(arr):
    """
    クイックソートの各ステップを表示しながら並び替える

    Args:
        arr (list): 並び替え対象の配列

    Returns:
        list: ソートされた配列
    """
    def quick_sort_recursive(arr, depth=0):
        indent = "  " * depth

        if len(arr) <= 1:
            print(f"{indent}配列長 <= 1: {arr}")
            return arr

        pivot = arr[len(arr) // 2]
        print(f"{indent}ピボット: {pivot}, 配列: {arr}")

        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]

        print(f"{indent}分割 - 左: {left}, 中央: {middle}, 右: {right}")

        sorted_left = quick_sort_recursive(left, depth + 1)
        sorted_right = quick_sort_recursive(right, depth + 1)

        result = sorted_left + middle + sorted_right
        print(f"{indent}結合結果: {result}")

        return result

    return quick_sort_recursive(arr)


def test_quick_sort():
    """テストケース"""
    print("=== クイックソートのテスト ===")

    # テストデータ
    test_array = [64, 34, 25, 12, 22, 11, 90, 5]

    print(f"元の配列: {test_array}")

    # 通常のクイックソート
    sorted_arr = quick_sort(test_array)
    print(f"クイックソート結果: {sorted_arr}")

    # インプレースクイックソート
    test_array2 = test_array.copy()
    quick_sort_inplace(test_array2)
    print(f"インプレースソート結果: {test_array2}")

    # ステップ表示付きソート
    print("\n=== ステップ表示付きソート ===")
    small_array = [5, 2, 8, 1, 9, 3]
    quick_sort_with_steps(small_array)


if __name__ == "__main__":
    test_quick_sort()
