"""
実行時間測定ユーティリティ
基本情報技術者試験（FE）科目B試験対策用
"""

import time
from functools import wraps


def timer(func):
    """
    関数の実行時間を測定するデコレータ

    Args:
        func: 測定対象の関数

    Returns:
        実行時間を表示する関数
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        execution_time = end_time - start_time
        print(f"{func.__name__}の実行時間: {execution_time:.6f}秒")
        return result
    return wrapper


def measure_time(func, *args, **kwargs):
    """
    関数の実行時間を測定して結果と時間を返す

    Args:
        func: 実行する関数
        *args: 関数の引数
        **kwargs: 関数のキーワード引数

    Returns:
        tuple: (結果, 実行時間)
    """
    start_time = time.time()
    result = func(*args, **kwargs)
    end_time = time.time()
    execution_time = end_time - start_time
    return result, execution_time


if __name__ == "__main__":
    # テスト用コード
    @timer
    def test_function():
        """テスト用の関数"""
        time.sleep(0.1)
        return "完了"

    result = test_function()
    print(f"結果: {result}")

    # measure_time関数のテスト
    def slow_calculation(n):
        total = 0
        for i in range(n):
            total += i
        return total

    result, exec_time = measure_time(slow_calculation, 1000000)
    print(f"計算結果: {result}, 実行時間: {exec_time:.6f}秒")
