"""
バブルソートアルゴリズム（シンプル版）
基本情報技術者試験（FE）科目B試験対策用

外部ライブラリ不要 - Python標準ライブラリのみ使用
"""

import time


def simple_timer(func):
    """シンプルな実行時間測定デコレータ"""
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__}の実行時間: {end - start:.6f}秒")
        return result
    return wrapper


@simple_timer
def bubble_sort(arr):
    """
    バブルソートで配列を昇順に並び替える

    Args:
        arr (list): 並び替え対象の配列

    Returns:
        list: ソートされた配列（元の配列は変更しない）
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
        print(f"\\n--- パス {i + 1} ---")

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


def test_bubble_sort():
    """テストケース - 外部ライブラリ不要"""
    print("=== バブルソートのテスト（シンプル版） ===")
    print("外部ライブラリ一切不要！Python標準ライブラリのみ使用")
    print()

    # テストデータ
    test_array = [64, 34, 25, 12, 22, 11, 90, 5]

    print(f"元の配列: {test_array}")

    # 昇順ソート
    sorted_asc = bubble_sort(test_array)
    print(f"昇順ソート結果: {sorted_asc}")
    print()

    # ステップ表示付きソート
    print("=== ステップ表示付きソート ===")
    small_array = [5, 2, 8, 1, 9]
    bubble_sort_with_steps(small_array)
    print()

    print("🎉 pip不要！標準ライブラリのみで完全動作！")


if __name__ == "__main__":
    test_bubble_sort()
