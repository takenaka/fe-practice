"""
実践例：疑似言語問題をPythonで実装する学習方法
基本情報技術者試験（FE）科目B試験対策

学習フロー：
1. 疑似言語問題を読む
2. Pythonで実装してみる
3. 実行して理解を深める
4. 解答確認で定着
"""

def practice_example():
    """
    線形探索の空欄補完問題を例にした学習実践
    """
    print("=== 疑似言語 × Python実装 学習例 ===\n")

    # Step 1: 疑似言語問題を読む
    print("📝 Step 1: 疑似言語問題")
    print("次のプログラム中の a と b に入れる正しい答えを選べ")
    print()
    print("整数型の配列：array ← {64, 34, 25, 12, 22, 11, 90, 5}")
    print("整数型：target ← 22")
    print("整数型：i, result")
    print("result ← -1")
    print()
    print("for (i を 0 から array の要素数-1 まで 1 ずつ増やす)")
    print("    if ( a )")  # 空欄1
    print("        b")      # 空欄2
    print("        break")
    print("    endif")
    print("endfor")
    print()

    # Step 2: Pythonで実装してみる
    print("🐍 Step 2: Pythonで実装してみる")
    print()

    def linear_search_practice(array, target):
        """疑似言語をPythonで実装"""
        result = -1

        print(f"配列: {array}")
        print(f"探索値: {target}")
        print()

        for i in range(len(array)):
            print(f"i={i}: array[{i}]={array[i]}")

            # 空欄aに相当する条件
            if array[i] == target:  # ← これが空欄aの答え
                print(f"  → 発見！ array[{i}] == {target}")
                result = i          # ← これが空欄bの答え
                print(f"  → result = {i}")
                break
            else:
                print(f"  → 不一致: {array[i]} != {target}")

        return result

    # Step 3: 実行して理解を深める
    print("▶️  Step 3: 実行して理解を深める")
    print()

    array = [64, 34, 25, 12, 22, 11, 90, 5]
    target = 22
    result = linear_search_practice(array, target)

    print(f"\n🎯 実行結果: {result}")
    print()

    # Step 4: 解答確認で定着
    print("✅ Step 4: 解答確認")
    print()
    print("疑似言語の空欄:")
    print("  a = array[i] = target  (配列要素と目標値の比較)")
    print("  b = result ← i        (インデックスを結果に格納)")
    print()

    print("🎓 学習効果:")
    print("  ✅ 疑似言語の読解ができた")
    print("  ✅ Python実装で動作を確認できた")
    print("  ✅ 空欄補完の理由が理解できた")
    print("  ✅ アルゴリズムの本質を掴めた")


def advanced_practice():
    """
    応用：他のアルゴリズムでも同様に実践
    """
    print("\n" + "="*50)
    print("🚀 応用例：二分探索も同じ方法で学習")
    print()

    def binary_search_practice(array, target):
        """二分探索のPython実装"""
        left = 0
        right = len(array) - 1

        print(f"ソート済み配列: {array}")
        print(f"探索値: {target}")
        print()

        step = 1
        while left <= right:
            mid = (left + right) // 2
            print(f"Step {step}: left={left}, right={right}, mid={mid}")
            print(f"  array[{mid}] = {array[mid]}")

            if array[mid] == target:
                print(f"  → 発見！")
                return mid
            elif array[mid] < target:
                print(f"  → {array[mid]} < {target} なので右半分を探索")
                left = mid + 1
            else:
                print(f"  → {array[mid]} > {target} なので左半分を探索")
                right = mid - 1

            step += 1
            print()

        return -1

    # ソート済み配列で二分探索
    sorted_array = [2, 5, 8, 12, 16, 23, 38]
    target = 16
    result = binary_search_practice(sorted_array, target)

    print(f"🎯 二分探索結果: {result}")
    print()
    print("💡 疑似言語の空欄補完問題でよく出る条件分岐:")
    print("  elseif (array[mid] < target)")
    print("      left ← mid + 1")
    print("  → これがPython実装で理解できる！")


if __name__ == "__main__":
    practice_example()
    advanced_practice()

    print("\n" + "="*60)
    print("🎉 結論：疑似言語×Python実装が最強の学習法！")
    print()
    print("📚 今後の学習:")
    print("  1. 各分野の疑似言語問題を読む")
    print("  2. Pythonで実装してみる")
    print("  3. 実行して動作確認")
    print("  4. 解答確認で理解定着")
    print()
    print("🎯 この方法により:")
    print("  ✅ FE試験の疑似言語読解力が向上")
    print("  ✅ AP試験のPython実装力も向上")
    print("  ✅ 実務で使える実装スキルが身につく")
    print("  ✅ アルゴリズムの本質的理解が深まる")
