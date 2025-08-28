# 探索問題003：線形探索の空欄補完（IPA公式形式準拠）

## 問題文

次のプログラム中の **a** と **b** に入れる正しい答えの組合せを，解答群の中から選べ。
ここで，配列の要素番号は0から始まる。

次のプログラムは，整数型の配列arrayから目標値targetを探索し、見つかった場合はその位置を、見つからなかった場合は-1を返す。

## 【プログラム】

```
整数型の配列：array ← {64, 34, 25, 12, 22, 11, 90, 5}
整数型：target ← 22
整数型：i, result
result ← -1

for (i を 0 から array の要素数-1 まで 1 ずつ増やす)
    if ( a )
        b
        break
    endif
endfor

return result
```

## 解答群

|  | a | b |
| :--: | :-- | :-- |
| ア | array[i] = target | result ← i |
| イ | array[i] = target | result ← array[i] |
| ウ | array[i] ≠ target | result ← i |
| エ | array[i] ≠ target | result ← -1 |
| オ | i = target | result ← array[i] |
| カ | i ≠ target | result ← i |

---

# 探索問題004：二分探索の条件分岐（IPA公式形式準拠）

## 問題文

次のプログラム中の **□** に入れる正しい答えを，解答群の中から選べ。

ソート済みの配列から目標値を効率的に探索する二分探索のプログラムである。

## 【プログラム】

```
整数型の配列：array ← {2, 5, 8, 12, 16, 23, 38}
整数型：target ← 16
整数型：left, right, mid
left ← 0
right ← 6

while (left ≤ right)
    mid ← (left + right) ÷ 2  （整数部のみ）
    if (array[mid] = target)
        return mid
    elseif ( □ )
        left ← mid + 1
    else
        right ← mid - 1
    endif
endwhile

return -1
```

## 解答群

ア　array[mid] < target
イ　array[mid] > target
ウ　array[mid] ≤ target
エ　array[mid] ≥ target
オ　mid < target
カ　mid > target
キ　left < target
ク　right > target
