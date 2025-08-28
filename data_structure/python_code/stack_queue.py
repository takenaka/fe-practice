"""
スタック・キューのデータ構造実装
基本情報技術者試験（FE）科目B試験対策用

問題例：
スタックとキューを実装し、それらを使った実際の処理を行うプログラムを作成する
"""

import sys
import os
from collections import deque
# 新しい構成でのutils パスの調整
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.timer import timer


class Stack:
    """スタック（LIFO: Last In First Out）の実装"""

    def __init__(self):
        self.items = []

    def push(self, item):
        """要素をスタックにプッシュ"""
        self.items.append(item)

    def pop(self):
        """スタックから要素をポップ"""
        if self.is_empty():
            raise IndexError("スタックが空です")
        return self.items.pop()

    def peek(self):
        """スタックの先頭要素を確認（取り出さない）"""
        if self.is_empty():
            raise IndexError("スタックが空です")
        return self.items[-1]

    def is_empty(self):
        """スタックが空かどうかを確認"""
        return len(self.items) == 0

    def size(self):
        """スタックのサイズを取得"""
        return len(self.items)

    def __str__(self):
        return f"Stack: {self.items} (top: {self.items[-1] if not self.is_empty() else 'None'})"


class Queue:
    """キュー（FIFO: First In First Out）の実装"""

    def __init__(self):
        self.items = deque()

    def enqueue(self, item):
        """要素をキューにエンキュー"""
        self.items.append(item)

    def dequeue(self):
        """キューから要素をデキュー"""
        if self.is_empty():
            raise IndexError("キューが空です")
        return self.items.popleft()

    def front(self):
        """キューの先頭要素を確認（取り出さない）"""
        if self.is_empty():
            raise IndexError("キューが空です")
        return self.items[0]

    def rear(self):
        """キューの末尾要素を確認"""
        if self.is_empty():
            raise IndexError("キューが空です")
        return self.items[-1]

    def is_empty(self):
        """キューが空かどうかを確認"""
        return len(self.items) == 0

    def size(self):
        """キューのサイズを取得"""
        return len(self.items)

    def __str__(self):
        return f"Queue: {list(self.items)} (front: {self.items[0] if not self.is_empty() else 'None'})"


@timer
def check_balanced_parentheses(expression):
    """
    スタックを使って括弧の対応をチェック

    Args:
        expression (str): チェックする式

    Returns:
        bool: 括弧が正しく対応している場合True
    """
    stack = Stack()
    opening = "({["
    closing = ")}]"
    pairs = {"(": ")", "{": "}", "[": "]"}

    for char in expression:
        if char in opening:
            stack.push(char)
        elif char in closing:
            if stack.is_empty():
                return False

            last_opening = stack.pop()
            if pairs[last_opening] != char:
                return False

    return stack.is_empty()


@timer
def reverse_string_with_stack(s):
    """
    スタックを使って文字列を反転

    Args:
        s (str): 反転する文字列

    Returns:
        str: 反転された文字列
    """
    stack = Stack()

    # 文字を一つずつスタックにプッシュ
    for char in s:
        stack.push(char)

    # スタックからポップして文字列を構築
    reversed_str = ""
    while not stack.is_empty():
        reversed_str += stack.pop()

    return reversed_str


@timer
def simulate_printer_queue(jobs):
    """
    キューを使ってプリンタの印刷待ちをシミュレート

    Args:
        jobs (list): 印刷ジョブのリスト
    """
    print("=== プリンタ待ちキューのシミュレーション ===")
    queue = Queue()

    # ジョブをキューに追加
    for job in jobs:
        queue.enqueue(job)
        print(f"ジョブ追加: {job}")

    print(f"\\n待機中のジョブ: {queue}")

    # ジョブを順番に処理
    print("\\n印刷開始:")
    while not queue.is_empty():
        current_job = queue.dequeue()
        print(f"印刷中: {current_job}")
        print(f"残り待ちジョブ数: {queue.size()}")

    print("全ての印刷ジョブ完了!")


def evaluate_postfix_expression(expression):
    """
    スタックを使って後置記法（逆ポーランド記法）を評価

    Args:
        expression (list): 後置記法の式（トークンのリスト）

    Returns:
        float: 計算結果
    """
    stack = Stack()

    for token in expression:
        if isinstance(token, (int, float)):
            stack.push(token)
        else:
            # 演算子の場合
            if stack.size() < 2:
                raise ValueError("不正な式です")

            right = stack.pop()
            left = stack.pop()

            if token == '+':
                result = left + right
            elif token == '-':
                result = left - right
            elif token == '*':
                result = left * right
            elif token == '/':
                if right == 0:
                    raise ValueError("ゼロで除算しようとしました")
                result = left / right
            else:
                raise ValueError(f"未知の演算子: {token}")

            stack.push(result)

    if stack.size() != 1:
        raise ValueError("不正な式です")

    return stack.pop()


class CircularQueue:
    """循環キューの実装"""

    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = 0
        self.rear = -1
        self.size = 0

    def enqueue(self, item):
        if self.is_full():
            raise OverflowError("キューが満杯です")

        self.rear = (self.rear + 1) % self.capacity
        self.queue[self.rear] = item
        self.size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("キューが空です")

        item = self.queue[self.front]
        self.queue[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return item

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == self.capacity

    def __str__(self):
        if self.is_empty():
            return "CircularQueue: []"

        items = []
        current = self.front
        for _ in range(self.size):
            items.append(self.queue[current])
            current = (current + 1) % self.capacity

        return f"CircularQueue: {items} (size: {self.size}/{self.capacity})"


def test_stack_queue():
    """スタック・キューのテスト"""
    print("=== スタックのテスト ===")

    # スタックの基本操作
    stack = Stack()

    for i in range(1, 6):
        stack.push(i)
        print(f"プッシュ: {i}, {stack}")

    while not stack.is_empty():
        popped = stack.pop()
        print(f"ポップ: {popped}, {stack}")

    # 括弧チェックのテスト
    test_expressions = [
        "((()))",
        "(()())",
        "((())",
        "([{}])",
        "([)]"
    ]

    print("\\n括弧の対応チェック:")
    for expr in test_expressions:
        result = check_balanced_parentheses(expr)
        print(f"'{expr}': {result}")

    # 文字列反転のテスト
    test_string = "Hello, World!"
    reversed_str = reverse_string_with_stack(test_string)
    print(f"\\n文字列反転: '{test_string}' -> '{reversed_str}'")

    print("\\n=== キューのテスト ===")

    # キューの基本操作
    queue = Queue()

    for i in range(1, 6):
        queue.enqueue(f"Task-{i}")
        print(f"エンキュー: Task-{i}, {queue}")

    while not queue.is_empty():
        dequeued = queue.dequeue()
        print(f"デキュー: {dequeued}, {queue}")

    # プリンタキューのシミュレーション
    print_jobs = ["文書1.pdf", "写真.jpg", "レポート.docx", "プレゼン.pptx"]
    simulate_printer_queue(print_jobs)

    # 後置記法の評価
    print("\\n=== 後置記法の評価 ===")
    postfix_expressions = [
        [3, 4, '+', 2, '*'],  # (3 + 4) * 2 = 14
        [15, 7, 1, 1, '+', '-', '*', 3, '+'],  # 15 * (7 - (1 + 1)) + 3 = 78
    ]

    for expr in postfix_expressions:
        result = evaluate_postfix_expression(expr)
        print(f"{expr} = {result}")

    # 循環キューのテスト
    print("\\n=== 循環キューのテスト ===")
    circular_queue = CircularQueue(5)

    for i in range(1, 6):
        circular_queue.enqueue(f"Item-{i}")
        print(circular_queue)

    # 2つデキューして2つエンキュー
    circular_queue.dequeue()
    circular_queue.dequeue()
    print(f"2つデキュー後: {circular_queue}")

    circular_queue.enqueue("Item-6")
    circular_queue.enqueue("Item-7")
    print(f"2つエンキュー後: {circular_queue}")


if __name__ == "__main__":
    test_stack_queue()
