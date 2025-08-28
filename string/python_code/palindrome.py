"""
回文判定・文字列処理
基本情報技術者試験（FE）科目B試験対策用

問題例：
文字列が回文（前から読んでも後ろから読んでも同じ）かどうかを判定するプログラムを作成する
"""

import sys
import os
import re
# 新しい構成でのutils パスの調整
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.timer import timer


@timer
def is_palindrome_simple(s):
    """
    シンプルな回文判定

    Args:
        s (str): 判定したい文字列

    Returns:
        bool: 回文の場合True、そうでなければFalse
    """
    return s == s[::-1]


@timer
def is_palindrome_ignore_case(s):
    """
    大文字小文字を無視した回文判定

    Args:
        s (str): 判定したい文字列

    Returns:
        bool: 回文の場合True、そうでなければFalse
    """
    s = s.lower()
    return s == s[::-1]


@timer
def is_palindrome_alphanumeric(s):
    """
    英数字のみを対象とした回文判定（空白・記号を無視）

    Args:
        s (str): 判定したい文字列

    Returns:
        bool: 回文の場合True、そうでなければFalse
    """
    # 英数字のみを抽出して小文字に変換
    clean_s = re.sub(r'[^a-zA-Z0-9]', '', s).lower()
    return clean_s == clean_s[::-1]


def is_palindrome_two_pointers(s):
    """
    二つのポインタを使った回文判定（空間効率が良い）

    Args:
        s (str): 判定したい文字列

    Returns:
        bool: 回文の場合True、そうでなければFalse
    """
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1

    return True


def find_palindromes_in_text(text):
    """
    テキスト内の回文単語を見つける

    Args:
        text (str): 検索対象のテキスト

    Returns:
        list: 見つかった回文のリスト
    """
    words = text.split()
    palindromes = []

    for word in words:
        # 記号を除去
        clean_word = re.sub(r'[^a-zA-Z0-9]', '', word).lower()
        if len(clean_word) > 1 and is_palindrome_simple(clean_word):
            palindromes.append(word)

    return palindromes


def longest_palindrome_substring(s):
    """
    文字列内の最長回文部分文字列を見つける

    Args:
        s (str): 検索対象の文字列

    Returns:
        str: 最長の回文部分文字列
    """
    if not s:
        return ""

    start = 0
    max_len = 1

    for i in range(len(s)):
        # 奇数長の回文をチェック
        left, right = i, i
        while left >= 0 and right < len(s) and s[left] == s[right]:
            if right - left + 1 > max_len:
                start = left
                max_len = right - left + 1
            left -= 1
            right += 1

        # 偶数長の回文をチェック
        left, right = i, i + 1
        while left >= 0 and right < len(s) and s[left] == s[right]:
            if right - left + 1 > max_len:
                start = left
                max_len = right - left + 1
            left -= 1
            right += 1

    return s[start:start + max_len]


def count_palindrome_substrings(s):
    """
    文字列内の回文部分文字列の個数を数える

    Args:
        s (str): 対象の文字列

    Returns:
        int: 回文部分文字列の個数
    """
    count = 0

    for i in range(len(s)):
        # 奇数長の回文
        left, right = i, i
        while left >= 0 and right < len(s) and s[left] == s[right]:
            count += 1
            left -= 1
            right += 1

        # 偶数長の回文
        left, right = i, i + 1
        while left >= 0 and right < len(s) and s[left] == s[right]:
            count += 1
            left -= 1
            right += 1

    return count


def test_palindrome():
    """テストケース"""
    print("=== 回文判定のテスト ===")

    # 基本的な回文判定テスト
    test_strings = [
        "racecar",
        "A man a plan a canal Panama",
        "race a car",
        "hello",
        "Madam",
        "12321",
        "12345"
    ]

    print("基本的な回文判定:")
    for s in test_strings:
        simple = is_palindrome_simple(s)
        ignore_case = is_palindrome_ignore_case(s)
        alphanumeric = is_palindrome_alphanumeric(s)

        print(f"'{s}':")
        print(f"  シンプル: {simple}")
        print(f"  大小文字無視: {ignore_case}")
        print(f"  英数字のみ: {alphanumeric}")
        print()

    # テキスト内の回文検索
    text = "The level of radar detection was civic in nature, noon was the time."
    palindromes = find_palindromes_in_text(text)
    print(f"テキスト内の回文: {palindromes}")

    # 最長回文部分文字列
    test_str = "babad"
    longest = longest_palindrome_substring(test_str)
    print(f"'{test_str}' の最長回文部分文字列: '{longest}'")

    # 回文部分文字列の個数
    test_str = "aab"
    count = count_palindrome_substrings(test_str)
    print(f"'{test_str}' 内の回文部分文字列の個数: {count}")


if __name__ == "__main__":
    test_palindrome()
