# 探索問題002：二分探索のトレース（実際の試験形式）

## 問題文（試験形式に準拠）

次の疑似言語で書かれたプログラムを実行する。

```
配列A[7] ← [2, 5, 8, 12, 16, 23, 38]
target ← 12
left ← 0
right ← 6
found ← False
index ← -1

left ≤ right かつ found = False の間繰り返す
    mid ← (left + right) ÷ 2 （整数部のみ）
    もし A[mid] = target ならば
        found ← True
        index ← mid
    そうでなければ もし A[mid] < target ならば
        left ← mid + 1
    そうでなければ
        right ← mid - 1
```

この疑似言語を実行したとき、各変数の値の変化を追跡せよ。

### 入力データ
- 配列A: [2, 5, 8, 12, 16, 23, 38]
- target: 12

### 問1
1回目のループ実行後の各変数の値はどれか。

**選択肢**
1. mid=3, left=0, right=6, found=False
2. mid=3, left=0, right=2, found=False
3. mid=3, left=4, right=6, found=False
4. mid=3, left=0, right=6, found=True

### 問2
2回目のループ実行後の各変数の値はどれか。

**選択肢**
1. mid=1, left=0, right=2, found=False
2. mid=1, left=0, right=2, found=True
3. mid=2, left=0, right=2, found=False
4. mid=2, left=0, right=2, found=True

### 問3
プログラム実行終了時の index の値はどれか。

**選択肢**
1. -1
2. 2
3. 3
4. 4

### 問4
このアルゴリズムのループ実行回数は何回か。

**選択肢**
1. 1回
2. 2回
3. 3回
4. 4回
