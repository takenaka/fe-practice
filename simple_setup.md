# シンプル学習環境（pipなし）

## 🎯 基本情報技術者試験（FE）科目B試験対策

**外部ライブラリは一切不要！** Pythonの標準ライブラリのみで学習できます。

## ✅ 必要な環境

- **Python 3.8以上**（標準ライブラリのみ）
- **pipのインストール不要**
- **外部ライブラリ不要**

## 🚀 即座に開始する方法

### 1. Python環境の確認

```bash
# Pythonのバージョン確認
python3 --version
# または
python --version

# Python 3.8以上であればOK
```

### 2. 直接実行

```bash
# 各分野のアルゴリズムを直接実行
python3 search/python_code/linear_search_simple.py
python3 sort/python_code/bubble_sort_simple.py
python3 numeric/python_code/fibonacci_simple.py
```

## 📚 標準ライブラリのみで使用している機能

### 使用している標準ライブラリ
- `sys` - システム固有のパラメータ
- `os` - オペレーティングシステム インターface
- `math` - 数学関数
- `re` - 正規表現
- `datetime` - 日付・時刻処理
- `collections.deque` - 効率的なキュー実装
- `time` - 時間関数

### 外部ライブラリは使用していません
- ❌ numpy, matplotlib (データ処理・可視化)
- ❌ pytest, black (開発・テスト支援)
- ❌ psutil (システム監視)
- ❌ jupyter (ノートブック環境)

## 🎓 FE試験に最適化された学習方法

### 最適な学習戦略：疑似言語 × Python実装
1. **疑似言語問題の読解**（Step 1）
   - `problems/` フォルダの空欄補完問題を読む
   - プログラムの目的と処理の流れを理解
   - 空欄に入るべき内容を推理

2. **Python実装で理解を深める**（Step 2 - 重要！）
   - 疑似言語を実際にPythonで実装してみる
   - 実行して動作を確認
   - デバッグを通して理解を確実にする

3. **解答確認と定着**（Step 3）
   - `answers/` フォルダで正解を確認
   - 疑似言語とPython実装を対比
   - 理解の定着を図る

### 実行時間測定（オプション）
標準ライブラリの`time`モジュールを使用：

```python
import time

def simple_timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__}の実行時間: {end - start:.6f}秒")
        return result
    return wrapper
```

## 📝 学習の進め方

### Step 1: 分野選択
```bash
cd search/     # 探索系
cd sort/       # ソート系
cd numeric/    # 数値計算系
cd string/     # 文字列操作
cd simulation/ # シミュレーション
cd data_structure/ # データ構造
```

### Step 2: 問題解答
```bash
# 問題を確認
cat problems/problem_001.md

# 解答を確認
cat answers/answer_001.md

# Python実装を実行
python3 python_code/実装例.py
```

## 🎯 FE試験対策のポイント（実際の試験形式準拠）

### 📝 **実際の試験形式**
- **CBT方式**（コンピュータ画面で受験）
- **多肢選択式**（選択肢から正解を選ぶ）
- **全20問・100分**（1問あたり5分）
- **疑似言語で出題**（特定言語ではない）

### 🎯 **最重要スキル：疑似言語の読解と空欄補完**
1. **疑似言語の読解**
   - プログラム全体の目的・動作を理解
   - 変数の役割と処理の流れを把握
   - 制御構造（if, for, while）の論理を理解

2. **空欄補完問題の解法**
   - 適切な条件式を選択
   - 正しい代入文を選択
   - プログラムの意図に合う選択肢を見分ける

3. **時間管理**
   - 1問5分の時間配分
   - 計算ミスを避ける正確性
   - 効率的なトレース手順の習得

## 💡 より簡単な環境が必要な場合

### オンライン環境での学習
- [Replit](https://replit.com/) - ブラウザでPython実行
- [Codepen](https://codepen.io/) - 簡単なコード実行
- [Python.org Shell](https://www.python.org/shell/) - 公式オンライン環境

### ローカル環境
```bash
# 単純にPythonスクリプトを実行するだけ
python3 ファイル名.py
```

**結論：pipは一切不要です！** 🎉
