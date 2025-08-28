"""
在庫管理シミュレーション
基本情報技術者試験（FE）科目B試験対策用

問題例：
商品の入荷・出荷・在庫確認を行う在庫管理システムをシミュレートするプログラムを作成する
"""

import sys
import os
from datetime import datetime, timedelta
# 新しい構成でのutils パスの調整
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.timer import timer


class Product:
    """商品クラス"""

    def __init__(self, product_id, name, price, initial_stock=0):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = initial_stock
        self.reserved_stock = 0  # 予約済み在庫
        self.transaction_history = []

    def __str__(self):
        return f"商品ID:{self.product_id}, 商品名:{self.name}, 価格:¥{self.price}, 在庫:{self.stock}"


class InventoryManager:
    """在庫管理システム"""

    def __init__(self):
        self.products = {}
        self.transaction_log = []

    def add_product(self, product_id, name, price, initial_stock=0):
        """
        商品を追加

        Args:
            product_id (str): 商品ID
            name (str): 商品名
            price (float): 価格
            initial_stock (int): 初期在庫数
        """
        if product_id in self.products:
            print(f"商品ID {product_id} は既に存在します")
            return False

        self.products[product_id] = Product(product_id, name, price, initial_stock)
        self.log_transaction("ADD_PRODUCT", product_id, initial_stock, f"商品追加: {name}")
        return True

    @timer
    def receive_stock(self, product_id, quantity):
        """
        入荷処理

        Args:
            product_id (str): 商品ID
            quantity (int): 入荷数量

        Returns:
            bool: 処理成功の可否
        """
        if product_id not in self.products:
            print(f"商品ID {product_id} が見つかりません")
            return False

        if quantity <= 0:
            print("入荷数量は正の値である必要があります")
            return False

        self.products[product_id].stock += quantity
        self.log_transaction("RECEIVE", product_id, quantity, "入荷")
        print(f"商品ID {product_id}: {quantity}個入荷完了")
        return True

    @timer
    def ship_stock(self, product_id, quantity):
        """
        出荷処理

        Args:
            product_id (str): 商品ID
            quantity (int): 出荷数量

        Returns:
            bool: 処理成功の可否
        """
        if product_id not in self.products:
            print(f"商品ID {product_id} が見つかりません")
            return False

        if quantity <= 0:
            print("出荷数量は正の値である必要があります")
            return False

        product = self.products[product_id]
        available_stock = product.stock - product.reserved_stock

        if available_stock < quantity:
            print(f"在庫不足: 利用可能在庫 {available_stock}個, 出荷要求 {quantity}個")
            return False

        product.stock -= quantity
        self.log_transaction("SHIP", product_id, -quantity, "出荷")
        print(f"商品ID {product_id}: {quantity}個出荷完了")
        return True

    def reserve_stock(self, product_id, quantity):
        """
        在庫予約

        Args:
            product_id (str): 商品ID
            quantity (int): 予約数量

        Returns:
            bool: 予約成功の可否
        """
        if product_id not in self.products:
            print(f"商品ID {product_id} が見つかりません")
            return False

        product = self.products[product_id]
        available_stock = product.stock - product.reserved_stock

        if available_stock < quantity:
            print(f"予約不可: 利用可能在庫 {available_stock}個, 予約要求 {quantity}個")
            return False

        product.reserved_stock += quantity
        self.log_transaction("RESERVE", product_id, quantity, "予約")
        return True

    def cancel_reservation(self, product_id, quantity):
        """
        予約キャンセル

        Args:
            product_id (str): 商品ID
            quantity (int): キャンセル数量

        Returns:
            bool: キャンセル成功の可否
        """
        if product_id not in self.products:
            return False

        product = self.products[product_id]
        if product.reserved_stock < quantity:
            print(f"キャンセル不可: 予約在庫 {product.reserved_stock}個, キャンセル要求 {quantity}個")
            return False

        product.reserved_stock -= quantity
        self.log_transaction("CANCEL_RESERVE", product_id, -quantity, "予約キャンセル")
        return True

    def check_stock(self, product_id=None):
        """
        在庫確認

        Args:
            product_id (str, optional): 特定商品のID。Noneの場合全商品表示
        """
        if product_id:
            if product_id in self.products:
                product = self.products[product_id]
                available = product.stock - product.reserved_stock
                print(f"{product}")
                print(f"  予約済み: {product.reserved_stock}個")
                print(f"  利用可能: {available}個")
            else:
                print(f"商品ID {product_id} が見つかりません")
        else:
            print("=== 全商品在庫状況 ===")
            for product in self.products.values():
                available = product.stock - product.reserved_stock
                print(f"{product}")
                print(f"  予約済み: {product.reserved_stock}個, 利用可能: {available}個")

    def get_low_stock_products(self, threshold=10):
        """
        在庫不足商品の検索

        Args:
            threshold (int): 在庫不足の閾値

        Returns:
            list: 在庫不足商品のリスト
        """
        low_stock = []
        for product in self.products.values():
            available = product.stock - product.reserved_stock
            if available <= threshold:
                low_stock.append((product, available))
        return low_stock

    def log_transaction(self, action, product_id, quantity, description):
        """取引ログの記録"""
        log_entry = {
            'timestamp': datetime.now(),
            'action': action,
            'product_id': product_id,
            'quantity': quantity,
            'description': description
        }
        self.transaction_log.append(log_entry)

    def show_transaction_history(self, limit=10):
        """取引履歴の表示"""
        print(f"=== 最新{limit}件の取引履歴 ===")
        recent_logs = self.transaction_log[-limit:]

        for log in recent_logs:
            timestamp = log['timestamp'].strftime('%Y-%m-%d %H:%M:%S')
            print(f"{timestamp} - {log['action']}: {log['product_id']} "
                  f"({log['quantity']:+d}) - {log['description']}")


def test_inventory_management():
    """在庫管理システムのテスト"""
    print("=== 在庫管理システムのテスト ===")

    # 在庫管理システムの初期化
    inventory = InventoryManager()

    # 商品追加
    inventory.add_product("P001", "ノートパソコン", 80000, 50)
    inventory.add_product("P002", "マウス", 2500, 100)
    inventory.add_product("P003", "キーボード", 8000, 30)

    # 初期在庫確認
    inventory.check_stock()

    print("\n=== 入荷・出荷テスト ===")

    # 入荷処理
    inventory.receive_stock("P001", 20)
    inventory.receive_stock("P002", 50)

    # 出荷処理
    inventory.ship_stock("P001", 15)
    inventory.ship_stock("P002", 30)

    # 予約処理
    print("\n=== 予約機能テスト ===")
    inventory.reserve_stock("P001", 10)
    inventory.reserve_stock("P003", 5)

    # 在庫確認
    print("\n=== 処理後の在庫状況 ===")
    inventory.check_stock()

    # 在庫不足商品の確認
    print("\n=== 在庫不足商品（閾値: 20） ===")
    low_stock = inventory.get_low_stock_products(20)
    for product, available in low_stock:
        print(f"{product.name}: 利用可能在庫 {available}個")

    # 取引履歴
    print("\n=== 取引履歴 ===")
    inventory.show_transaction_history()


if __name__ == "__main__":
    test_inventory_management()
