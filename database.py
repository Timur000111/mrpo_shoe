"""database.py — Слой доступа к данным (паттерн Singleton)."""
import sqlite3

DB_PATH = "shoe_store.db"


class Database:

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._conn = None
        return cls._instance

    def get_connection(self) -> sqlite3.Connection:
        if self._conn is None:
            self._conn = sqlite3.connect(DB_PATH, check_same_thread=False)
            self._conn.row_factory = sqlite3.Row
            self._conn.execute("PRAGMA foreign_keys = ON")
        return self._conn

    def get_user_by_credentials(self, login: str, password: str):
        cursor = self.get_connection().execute(
            """SELECT u.id, u.login, u.full_name, r.name AS role
               FROM users u
               JOIN roles r ON u.role_id = r.id
               WHERE u.login = ? AND u.password = ?""",
            (login, password),
        )
        return cursor.fetchone()

    def get_categories(self):
        cursor = self.get_connection().execute(
            "SELECT id, name FROM categories ORDER BY name"
        )
        return cursor.fetchall()

    def get_manufacturers(self):
        cursor = self.get_connection().execute(
            "SELECT id, name FROM manufacturers ORDER BY name"
        )
        return cursor.fetchall()

    def get_suppliers(self):
        cursor = self.get_connection().execute(
            "SELECT id, name FROM suppliers ORDER BY name"
        )
        return cursor.fetchall()

    def get_or_create_supplier(self, name: str) -> int:
        conn = self.get_connection()
        row = conn.execute(
            "SELECT id FROM suppliers WHERE LOWER(name) = LOWER(?)", (name,)
        ).fetchone()
        if row:
            return row["id"]
        cursor = conn.execute(
            "INSERT INTO suppliers (name) VALUES (?)", (name,)
        )
        conn.commit()
        return cursor.lastrowid

    def get_all_products(self):
        """Возвращает все товары с раскрытыми внешними ключами."""
        cursor = self.get_connection().execute(
            """SELECT p.id, p.article, p.name, c.name AS category,
                      p.description, m.name AS manufacturer,
                      s.name AS supplier, p.price, p.unit,
                      p.stock_quantity, p.discount, p.image_path
               FROM products p
               JOIN categories   c ON p.category_id     = c.id
               JOIN manufacturers m ON p.manufacturer_id = m.id
               JOIN suppliers     s ON p.supplier_id     = s.id
               ORDER BY p.id"""
        )
        return cursor.fetchall()

    def get_product_by_id(self, product_id: int):
        cursor = self.get_connection().execute(
            """SELECT id, article, name, category_id, description,
                      manufacturer_id, supplier_id, price, unit,
                      stock_quantity, discount, image_path
               FROM products WHERE id = ?""",
            (product_id,),
        )
        return cursor.fetchone()

    def add_product(self, article, name, category_id, description,
                    manufacturer_id, supplier_id, price, unit,
                    stock_quantity, discount, image_path):
        conn = self.get_connection()
        conn.execute(
            """INSERT INTO products
               (article, name, category_id, description, manufacturer_id,
                supplier_id, price, unit, stock_quantity, discount, image_path)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (article, name, category_id, description, manufacturer_id,
             supplier_id, price, unit, stock_quantity, discount, image_path),
        )
        conn.commit()

    def update_product(self, product_id, article, name, category_id,
                       description, manufacturer_id, supplier_id, price,
                       unit, stock_quantity, discount, image_path):
        conn = self.get_connection()
        conn.execute(
            """UPDATE products SET article=?, name=?, category_id=?,
               description=?, manufacturer_id=?, supplier_id=?, price=?,
               unit=?, stock_quantity=?, discount=?, image_path=?
               WHERE id=?""",
            (article, name, category_id, description, manufacturer_id,
             supplier_id, price, unit, stock_quantity, discount,
             image_path, product_id),
        )
        conn.commit()

    def delete_product(self, product_id: int):
        conn = self.get_connection()
        conn.execute("DELETE FROM products WHERE id = ?", (product_id,))
        conn.commit()

    def is_product_in_orders(self, product_id: int) -> bool:
        cursor = self.get_connection().execute(
            "SELECT COUNT(*) FROM order_items WHERE product_id = ?",
            (product_id,),
        )
        return cursor.fetchone()[0] > 0

    def get_all_orders(self):
        """Возвращает все заказы с адресом и статусом."""
        cursor = self.get_connection().execute(
            """SELECT o.id, o.article, os.name AS status,
                      pp.address AS pickup_address,
                      o.order_date, o.delivery_date
               FROM orders o
               JOIN order_statuses os ON o.status_id = os.id
               JOIN pickup_points pp ON o.pickup_point_id = pp.id
               ORDER BY o.id"""
        )
        return cursor.fetchall()

    def get_order_statuses(self):
        cursor = self.get_connection().execute(
            "SELECT id, name FROM order_statuses ORDER BY id"
        )
        return cursor.fetchall()

    def get_pickup_points(self):
        cursor = self.get_connection().execute(
            "SELECT id, address FROM pickup_points ORDER BY id"
        )
        return cursor.fetchall()

    def get_order_by_id(self, order_id: int):
        cursor = self.get_connection().execute(
            "SELECT * FROM orders WHERE id = ?", (order_id,),
        )
        return cursor.fetchone()

    def add_order(self, article, status_id, pickup_point_id,
                  order_date, delivery_date):
        conn = self.get_connection()
        conn.execute(
            """INSERT INTO orders (article, status_id,
               pickup_point_id, order_date, delivery_date)
               VALUES (?, ?, ?, ?, ?)""",
            (article, status_id, pickup_point_id,
             order_date, delivery_date),
        )
        conn.commit()

    def update_order(self, order_id, article, status_id,
                     pickup_point_id, order_date, delivery_date):
        conn = self.get_connection()
        conn.execute(
            """UPDATE orders SET article=?, status_id=?,
               pickup_point_id=?, order_date=?,
               delivery_date=? WHERE id=?""",
            (article, status_id, pickup_point_id,
             order_date, delivery_date, order_id),
        )
        conn.commit()

    def delete_order(self, order_id: int):
        conn = self.get_connection()
        conn.execute("DELETE FROM orders WHERE id = ?", (order_id,))
        conn.commit()
