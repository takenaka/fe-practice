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

### 疑似言語重視の学習
1. `problems/` フォルダの疑似言語問題を解く
2. `answers/` フォルダで解答を確認
3. `python_code/` でアルゴリズムの動作を理解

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

## 🎯 FE試験対策のポイント

1. **疑似言語の理解が最重要**
   - Python実装は理解を深めるための補助
   - 実際の試験は疑似言語で出題

2. **アルゴリズムの本質理解**
   - 時間計算量・空間計算量の把握
   - データ構造の適切な選択

3. **手順のトレース**
   - アルゴリズムの実行過程を追う
   - デバッグ的な思考力を養う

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
