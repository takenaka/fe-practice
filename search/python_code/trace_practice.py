"""
アルゴリズムトレース練習ツール
基本情報技術者試験（FE）科目B試験対策用

実際の試験形式：疑似言語のトレース（手動実行）練習
"""

def binary_search_trace_practice():
    """
    二分探索のトレース練習
    実際の試験では手動で計算するが、Pythonで検証可能
    """
    print("=== 二分探索のトレース練習 ===")
    print("試験形式：疑似言語を手動でトレースする")
    print()

    # 問題設定
    A = [2, 5, 8, 12, 16, 23, 38]
    target = 12

    print(f"配列A: {A}")
    print(f"インデックス: {list(range(len(A)))}")
    print(f"target: {target}")
    print()

    # 初期状態
    left = 0
    right = 6
    found = False
    index = -1
    loop_count = 0

    print("=== トレース開始 ===")
    print(f"初期状態: left={left}, right={right}, found={found}, index={index}")
    print()

    # トレース実行（試験では手動で行う）
    while left <= right and not found:
        loop_count += 1
        print(f"--- {loop_count}回目のループ ---")

        # 中間点を計算
        mid = (left + right) // 2
        print(f"mid = (left + right) ÷ 2 = ({left} + {right}) ÷ 2 = {mid}")
        print(f"A[{mid}] = {A[mid]}, target = {target}")

        # 比較
        if A[mid] == target:
            print(f"A[mid] = target なので:")
            found = True
            index = mid
            print(f"  found = True, index = {index}")
        elif A[mid] < target:
            print(f"A[mid] < target なので:")
            left = mid + 1
            print(f"  left = mid + 1 = {left}")
        else:
            print(f"A[mid] > target なので:")
            right = mid - 1
            print(f"  right = mid - 1 = {right}")

        print(f"ループ終了時: left={left}, right={right}, found={found}, index={index}")
        print()

        # 継続条件の確認
        condition = left <= right and not found
        print(f"継続条件: left <= right かつ found = False")
        print(f"  {left} <= {right} = {left <= right}")
        print(f"  found = False = {not found}")
        print(f"  継続条件 = {condition}")
        print()

    print("=== トレース終了 ===")
    print(f"最終結果:")
    print(f"  index = {index}")
    print(f"  ループ実行回数 = {loop_count}")
    print()

    # 試験形式の選択肢例
    print("=== 試験形式の問題例 ===")
    print("問：プログラム実行終了時のindexの値はどれか？")
    print("1. -1")
    print("2. 2")
    print("3. 3")
    print("4. 4")
    print(f"正解: 3. {index}")


def trace_practice_template():
    """
    トレース練習のテンプレート
    任意のアルゴリズムに適用可能
    """
    print("\n=== トレース練習のコツ ===")

    tips = [
        "1. 初期値を必ず記録する",
        "2. 各ステップで変数の値を更新する",
        "3. 条件分岐を正確に判定する",
        "4. ループ条件を毎回確認する",
        "5. 計算ミス（特に整数除算）に注意する",
        "6. 配列のインデックス範囲を確認する",
        "7. 表を作って整理する"
    ]

    for tip in tips:
        print(f"  ✅ {tip}")

    print()
    print("📝 実際の試験では:")
    print("  - 疑似言語で出題される")
    print("  - 手動で計算する（Python実行はなし）")
    print("  - 多肢選択式で答えを選ぶ")
    print("  - 正確な出力/結果を求める")


if __name__ == "__main__":
    binary_search_trace_practice()
    trace_practice_template()
