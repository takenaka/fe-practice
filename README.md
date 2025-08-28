# 基本情報技術者試験（FE）科目B試験対策 + 応用情報技術者試験（AP）準備

## 概要

このリポジトリは、**基本情報技術者試験（FE）の科目B試験対策**と**応用情報技術者試験（AP）準備**のための問題集と回答を記録・管理するためのリポジトリです。

## 🎯 学習レベル別の活用方法

### **レベル1：FE試験対策**
- 疑似言語の読解・空欄補完（最重要）
- `problems/`、`answers/` フォルダで基礎学習

### **レベル2：AP試験準備**
- Python実装スキルの習得（重要）
- `python_code/` フォルダで実装力強化
- アルゴリズムの実装練習

### 科目B試験（旧午後試験）の特徴

- **試験時間**: 100分
- **出題形式**: 多肢選択式（小問形式）
- **問題数**: 20問（全問必須回答）
- **出題内容**:
  - アルゴリズムとプログラミング（約80%）
  - 情報セキュリティ（約20%）
- **プログラミング言語**: 疑似言語に統一

## リポジトリ構成

```text
FE/
├── README.md
├── simple_setup.md          # 🎯 pip不要！FE試験対策（推奨）
├── python_setup.md          # Python環境構築ガイド（開発者向け・FE試験には不要）
├── requirements.txt          # Python環境設定（開発者向け・FE試験には不要）
├── utils/                   # 共通ユーティリティ
│   └── timer.py            # 実行時間測定ツール
├── search/                  # 探索系アルゴリズム
│   ├── problems/           # 問題集
│   ├── answers/            # 解答・解説
│   └── python_code/        # Python実装例
├── sort/                    # ソート系アルゴリズム
│   ├── problems/           # 問題集
│   ├── answers/            # 解答・解説
│   └── python_code/        # Python実装例
├── numeric/                 # 数値計算系
│   ├── problems/           # 問題集
│   ├── answers/            # 解答・解説
│   └── python_code/        # Python実装例
├── string/                  # 文字列操作
│   ├── problems/           # 問題集
│   ├── answers/            # 解答・解説
│   └── python_code/        # Python実装例
├── simulation/              # シミュレーション・処理系
│   ├── problems/           # 問題集
│   ├── answers/            # 解答・解説
│   └── python_code/        # Python実装例
├── data_structure/          # データ構造利用
│   ├── problems/           # 問題集
│   ├── answers/            # 解答・解説
│   └── python_code/        # Python実装例
└── notes/                   # 学習メモ・まとめ
    ├── pseudocode/         # 疑似言語学習メモ
    └── concepts/           # 概念・理論のまとめ
```

## 使用方法

### 基本的な学習フロー

1. **環境セットアップ**

   ### 🎯 簡単スタート（推奨）- pip不要！
   ```bash
   # Python 3.8以上があればOK！外部ライブラリ一切不要
   python3 --version  # バージョン確認

   # 即座に実行可能
   python3 search/python_code/linear_search_simple.py
   ```

   ### 📚 上級者向け - 開発環境フル構築
   ```bash
   # Python環境の構築
   python -m venv fe_study_env
   source fe_study_env/bin/activate  # Windows: fe_study_env\Scripts\activate
   pip install -r requirements.txt
   ```

2. **最適な問題解答手順**
   - 各分野（`search/`, `sort/`, `numeric/`など）を選択
   - `problems/` フォルダから疑似言語問題を読む
   - **疑似言語をPythonで実装してみる**（重要！）
   - 実行して動作を確認・理解を深める
   - `answers/` フォルダで正解を確認
   - `python_code/` の模範実装と比較

3. **Python実装例の実行**

   ### 🎯 FE試験対策（シンプル版・pip不要）
   ```bash
   # 疑似言語理解の補助として
   python3 search/python_code/linear_search_simple.py
   python3 sort/python_code/bubble_sort_simple.py
   python3 numeric/python_code/fibonacci_simple.py
   ```

   ### 🚀 AP試験準備（実装スキル強化版）
   ```bash
   # 実際のプログラミング力を身につける
   python3 search/python_code/linear_search.py
   python3 sort/python_code/bubble_sort.py
   python3 numeric/python_code/fibonacci.py
   python3 string/python_code/palindrome.py
   python3 simulation/python_code/inventory_management.py
   python3 data_structure/python_code/stack_queue.py
   ```

4. **学習記録**
   - 理解が不十分な場合は `notes/` フォルダにメモを記録
   - 間違えた問題や重要なポイントを整理

## 学習のポイント

### 試験対策の重点事項

- **疑似言語の習得**: プログラミング言語が疑似言語に統一されたため、疑似言語の読解と記述に慣れる
- **時間管理**: 100分で20問（全問必須）を解く時間配分を習得（1問あたり5分程度）
- **アルゴリズム重点学習**: 出題の約80%がアルゴリズムとプログラミングのため集中的に学習
- **情報セキュリティの基礎**: 出題の約20%を占める分野として確実に得点する
- **IRT方式対応**: 項目応答理論による採点のため、できるだけ多くの問題に正答することが重要

### 6つの重要分野

1. **探索系（search/）**
   - 線形探索で配列中の最大・最小値を求める
   - 二分探索で目標値の位置を探す
   - 深さ優先探索（DFS）で迷路やグラフを探索
   - 幅優先探索（BFS）で最短経路を求める

2. **ソート系（sort/）**
   - バブルソート、挿入ソート、選択ソートの実装
   - マージソート・クイックソートで効率的にソート
   - 安定ソートと非安定ソートの違いを利用した問題

3. **数値・計算系（numeric/）**
   - フィボナッチ数列の計算
   - 素数判定・エラトステネスの篩
   - 最大公約数・最小公倍数の計算
   - 約数・倍数に関する判定
   - 累積和や差分配列を使った区間計算

4. **文字列操作（string/）**
   - 回文判定
   - 部分文字列検索（ナイーブ法、KMPは応用）
   - 文字列の置換・整形・ソート
   - 英単語出現回数の集計

5. **シミュレーション・処理系（simulation/）**
   - 在庫管理や操作手順のシミュレーション
   - 移動ルールに基づく座標計算
   - ゲームや盤面のステータス更新
   - 条件付きの集計やフィルタリング

6. **データ構造利用（data_structure/）**
   - スタック・キューを使った処理
   - 優先度付きキューで最小値・最大値を取り出す
   - 連想配列（辞書）で頻度集計
   - リストやセットを用いた集合操作

### 効果的な学習方法

- **段階的学習**: 基本問題から応用問題へ段階的に取り組む
- **実装と理解**: 疑似言語だけでなくPython実装も確認して理解を深める
- **定期復習**: 一度解けた問題も定期的に復習する
- **時間測定**: 実際の試験時間を意識した問題演習を行う

## 注意事項

- **2023年4月以降の新制度**に対応した教材を使用することを強く推奨します
- CBT方式となったため、従来の紙ベースの過去問題とは出題形式が異なります

## 参考リンク

- [IPA 独立行政法人 情報処理推進機構](https://www.ipa.go.jp/)
- [基本情報技術者試験 公式サイト](https://www.ipa.go.jp/shiken/kubun/fe.html)

---

## 応援メッセージ

**Good Luck! 🍀**
