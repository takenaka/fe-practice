# Python実行環境のセットアップ（上級者・開発者向け）

⚠️ **基本情報技術者試験（FE）対策には不要です**

FE科目B試験対策だけが目的の場合は **`simple_setup.md`** をご利用ください。
このファイルは**本格的なPython開発環境**を構築したい方向けです。

## 前提条件
- Python 3.8以上がインストールされていること
- pipが使用可能であること
- 本格的な開発環境が必要な場合

## 🚨 FE試験対策なら simple_setup.md を推奨

**基本情報技術者試験（FE）科目B試験**の対策なら：
- **外部ライブラリは一切不要**
- **Python標準ライブラリのみで十分**
- **`simple_setup.md`で即座に学習開始可能**

以下は**本格的な開発環境**を構築したい上級者向けの手順です。

## セットアップ手順（開発者向け）

### 1. 仮想環境の作成（推奨）

```bash
# 仮想環境を作成
python -m venv fe_study_env

# 仮想環境をアクティベート
# macOS/Linux:
source fe_study_env/bin/activate
# Windows:
# fe_study_env\Scripts\activate
```

### 2. 依存パッケージのインストール

```bash
# requirements.txtからパッケージをインストール
pip install -r requirements.txt
```

### 3. 使用方法

#### 基本的なPythonファイルの実行
```bash
# 各分野のPythonコードを実行
python python_code/search/linear_search.py
python python_code/sort/bubble_sort.py
```

#### テスト実行
```bash
# 全てのテストを実行
pytest python_code/ -v

# 特定の分野のテストを実行
pytest python_code/search/ -v
```

#### Jupyter Notebookでの学習（オプション）
```bash
# Jupyter Notebookを起動
jupyter notebook

# または Jupyter Lab
jupyter lab
```

## ファイル構成
```
python_code/
├── search/           # 探索系アルゴリズム
├── sort/             # ソート系アルゴリズム
├── numeric/          # 数値計算系
├── string/           # 文字列操作
├── simulation/       # シミュレーション・処理系
├── data_structure/   # データ構造利用
└── utils/           # 共通ユーティリティ
```

## コーディング規約
- PEP8に準拠（blackでフォーマット）
- 関数とクラスには適切なdocstringを記述
- テストコードも併せて実装
- 実行時間を測定できるようにtimer関数を利用
