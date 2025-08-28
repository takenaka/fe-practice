"""
バブルソートアルゴリズム
基本情報技術者試験（FE）科目B試験対策用

問題例：
配列をバブルソートで昇順に並び替えるプログラムを作成する
"""

import sys
import os
# 新しい構成でのutils パスの調整
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.timer import timer


@timer
def bubble_sort(arr):
    """
    バブルソートで配列を昇順に並び替える

    Args:
        arr (list): 並び替え対象の配列

    Returns:
        list: ソートされた配列（元の配列は変更しない）

    Time Complexity: O(n^2)
    Space Complexity: O(1)
    """
    # コピーを作成（元の配列を変更しないため）
    sorted_arr = arr.copy()
    n = len(sorted_arr)

    # 外側のループ：パス数を制御
    for i in range(n):
        # 内側のループ：隣接要素の比較・交換
        swapped = False  # 最適化：交換が発生しなかった場合は終了

        for j in range(0, n - i - 1):
            if sorted_arr[j] > sorted_arr[j + 1]:
                # 隣接する要素を交換
                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
                swapped = True

        # 交換が発生しなかった場合、配列は既にソート済み
        if not swapped:
            break

    return sorted_arr


@timer
def bubble_sort_with_steps(arr):
    """
    バブルソートの各ステップを表示しながら並び替える

    Args:
        arr (list): 並び替え対象の配列

    Returns:
        list: ソートされた配列
    """
    sorted_arr = arr.copy()
    n = len(sorted_arr)

    print(f"初期状態: {sorted_arr}")

    for i in range(n):
        swapped = False
        print(f"\n--- パス {i + 1} ---")

        for j in range(0, n - i - 1):
            if sorted_arr[j] > sorted_arr[j + 1]:
                # 交換前の状態を表示
                print(f"  交換: {sorted_arr[j]} と {sorted_arr[j + 1]}")

                # 隣接する要素を交換
                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
                swapped = True

                # 交換後の状態を表示
                print(f"  結果: {sorted_arr}")

        if not swapped:
            print("  交換なし - ソート完了")
            break

    return sorted_arr


def bubble_sort_descending(arr):
    """
    バブルソートで配列を降順に並び替える

    Args:
        arr (list): 並び替え対象の配列

    Returns:
        list: 降順でソートされた配列
    """
    sorted_arr = arr.copy()
    n = len(sorted_arr)

    for i in range(n):
        swapped = False

        for j in range(0, n - i - 1):
            # 降順の場合は不等号を逆にする
            if sorted_arr[j] < sorted_arr[j + 1]:
                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
                swapped = True

        if not swapped:
            break

    return sorted_arr


def test_bubble_sort():
    """テストケース"""
    print("=== バブルソートのテスト ===")

    # テストデータ
    test_array = [64, 34, 25, 12, 22, 11, 90, 5]

    print(f"元の配列: {test_array}")

    # 昇順ソート
    sorted_asc = bubble_sort(test_array)
    print(f"昇順ソート結果: {sorted_asc}")

    # 降順ソート
    sorted_desc = bubble_sort_descending(test_array)
    print(f"降順ソート結果: {sorted_desc}")

    # ステップ表示付きソート
    print("\n=== ステップ表示付きソート ===")
    small_array = [5, 2, 8, 1, 9]
    bubble_sort_with_steps(small_array)


if __name__ == "__main__":
    test_bubble_sort()
