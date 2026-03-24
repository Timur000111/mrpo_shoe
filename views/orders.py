"""views/orders.py — Экран заказов для менеджера и администратора."""
import tkinter as tk
from tkinter import ttk, messagebox
from database import Database

FONT = "Times New Roman"
COLOR_BG = "#FFFFFF"
COLOR_SECONDARY = "#7FFF00"
COLOR_ACCENT = "#00FA9A"
COLOR_LOGOUT_BTN = "#FF6B6B"

ROLE_LABELS = {
    "Администратор": "Администратор",
    "Менеджер": "Менеджер",
}

ORDER_COLS = ("id", "article", "status", "pickup_address",
              "order_date", "delivery_date")
ORDER_LABELS = {
    "id": "ID", "article": "Артикул",
    "status": "Статус заказа",
    "pickup_address": "Адрес пункта выдачи",
    "order_date": "Дата заказа",
    "delivery_date": "Дата выдачи",
}
ORDER_WIDTHS = {
    "id": 40, "article": 200, "status": 110,
    "pickup_address": 320,
    "order_date": 110, "delivery_date": 110,
}


class OrdersFrame(tk.Frame):

    def __init__(self, parent, app, user: dict):
        super().__init__(parent, bg=COLOR_BG)
        self.app = app
        self.user = user
        self.role = user.get("role", "guest")
        self.db = Database()
        self._build_ui()
        self._load_orders()

    def _is_admin(self):
        return self.role == "Администратор"

    def _build_ui(self):
        self.app.title("Заказы — Магазин обуви")
        self._build_top_bar()
        if self._is_admin():
            self._build_admin_bar()
        self._build_table()

    def _build_top_bar(self):
        bar = tk.Frame(self, bg=COLOR_SECONDARY, pady=8)
        bar.pack(fill=tk.X)

        tk.Label(bar, text="Магазин обуви — Заказы",
                 font=(FONT, 14, "bold"),
                 bg=COLOR_SECONDARY).pack(side=tk.LEFT, padx=12)

        tk.Button(bar, text="Выход", font=(FONT, 10),
                  bg=COLOR_LOGOUT_BTN, fg="white", cursor="hand2",
                  command=self._on_logout
                  ).pack(side=tk.RIGHT, padx=10)

        role_text = ROLE_LABELS.get(self.role, self.role)
        full_name = self.user.get("full_name", "Гость")
        tk.Label(bar, text=f"{full_name}  |  {role_text}",
                 font=(FONT, 11),
                 bg=COLOR_SECONDARY).pack(side=tk.RIGHT, padx=10)

        tk.Button(bar, text="Товары", font=(FONT, 10),
                  bg=COLOR_ACCENT, cursor="hand2",
                  command=self._show_products
                  ).pack(side=tk.RIGHT, padx=5)

    def _build_admin_bar(self):
        bar = tk.Frame(self, bg=COLOR_BG, pady=4)
        bar.pack(fill=tk.X, padx=12)

        tk.Button(bar, text="+ Добавить заказ",
                  font=(FONT, 11, "bold"), bg=COLOR_SECONDARY,
                  cursor="hand2",
                  command=self._open_add_form).pack(side=tk.LEFT)
        tk.Button(bar, text="Удалить заказ", font=(FONT, 11),
                  bg=COLOR_LOGOUT_BTN, fg="white", cursor="hand2",
                  command=self._delete_selected
                  ).pack(side=tk.LEFT, padx=10)

    def _build_table(self):
        wrapper = tk.Frame(self)
        wrapper.pack(fill=tk.BOTH, expand=True, padx=12, pady=6)

        self.tree = ttk.Treeview(
            wrapper, columns=ORDER_COLS, show="headings",
            selectmode="browse",
        )
        for col in ORDER_COLS:
            self.tree.heading(col, text=ORDER_LABELS[col])
            self.tree.column(col, width=ORDER_WIDTHS[col],
                             anchor="center")

        vsb = ttk.Scrollbar(wrapper, orient="vertical",
                            command=self.tree.yview)
        self.tree.configure(yscrollcommand=vsb.set)
        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        wrapper.grid_rowconfigure(0, weight=1)
        wrapper.grid_columnconfigure(0, weight=1)

        if self._is_admin():
            self.tree.bind("<Double-1>", self._on_row_double_click)

    def _load_orders(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        orders = self.db.get_all_orders()
        for o in orders:
            self.tree.insert("", "end", iid=str(o["id"]), values=(
                o["id"], o["article"], o["status"],
                o["pickup_address"],
                o["order_date"], o["delivery_date"],
            ))

    def _on_logout(self):
        self.app.show_login()

    def _show_products(self):
        self.app.show_products(self.user)

    def _on_row_double_click(self, _event):
        item = self.tree.focus()
        if item:
            OrderEditWindow(self.app, self.db, int(item),
                            self._load_orders)

    def _open_add_form(self):
        OrderEditWindow(self.app, self.db, None,
                        self._load_orders)

    def _delete_selected(self):
        item = self.tree.focus()
        if not item:
            messagebox.showwarning("Предупреждение",
                                   "Выберите заказ для удаления.")
            return
        order_id = int(item)
        if not messagebox.askyesno(
            "Подтверждение",
            "Удалить выбранный заказ?\n"
            "Это действие нельзя отменить.",
            icon="warning",
        ):
            return
        self.db.delete_order(order_id)
        messagebox.showinfo("Удалено", "Заказ удалён.")
        self._load_orders()


class OrderEditWindow(tk.Toplevel):
    """Форма добавления / редактирования заказа."""

    def __init__(self, parent, db, order_id, on_save):
        super().__init__(parent)
        self.db = db
        self.order_id = order_id
        self.on_save = on_save

        title = "Редактирование заказа" if order_id else "Добавление заказа"
        self.title(title)
        self.geometry("600x350")
        self.configure(bg=COLOR_BG)
        self.resizable(False, False)
        self.grab_set()

        self._statuses = self.db.get_order_statuses()
        self._status_map = {s["name"]: s["id"] for s in self._statuses}
        self._points = self.db.get_pickup_points()
        self._point_map = {p["address"]: p["id"] for p in self._points}

        self._build_form()
        if order_id:
            self._fill_from_db()

    def _build_form(self):
        frm = tk.Frame(self, bg=COLOR_BG, padx=20, pady=15)
        frm.pack(fill=tk.BOTH, expand=True)

        title_text = "Редактирование заказа" if self.order_id \
            else "Добавление заказа"
        tk.Label(frm, text=title_text,
                 font=(FONT, 14, "bold"),
                 bg=COLOR_BG).grid(row=0, column=0, columnspan=2,
                                   pady=(0, 15))

        # Артикул
        self._article_var = tk.StringVar()
        self._add_row(frm, 1, "Артикул: *", self._article_var)

        # Статус заказа (выпадающий список)
        self._status_var = tk.StringVar()
        self._add_combo(frm, 2, "Статус заказа: *",
                        self._status_var,
                        list(self._status_map.keys()))

        # Адрес пункта выдачи (выпадающий список)
        self._point_var = tk.StringVar()
        self._add_combo(frm, 3, "Адрес пункта выдачи: *",
                        self._point_var,
                        list(self._point_map.keys()))

        # Дата заказа
        self._date_var = tk.StringVar()
        self._add_row(frm, 4, "Дата заказа: *", self._date_var)

        # Дата выдачи
        self._delivery_var = tk.StringVar()
        self._add_row(frm, 5, "Дата выдачи:", self._delivery_var)

        # Кнопки
        btn_bar = tk.Frame(frm, bg=COLOR_BG)
        btn_bar.grid(row=6, column=0, columnspan=2, pady=20)
        tk.Button(btn_bar, text="Сохранить",
                  font=(FONT, 12, "bold"), bg=COLOR_ACCENT,
                  width=14, command=self._on_save
                  ).pack(side=tk.LEFT, padx=10)
        tk.Button(btn_bar, text="Отмена", font=(FONT, 12),
                  bg=COLOR_LOGOUT_BTN, fg="white", width=14,
                  command=self.destroy).pack(side=tk.LEFT, padx=10)

    def _add_row(self, parent, row, label, var):
        tk.Label(parent, text=label, font=(FONT, 11),
                 bg=COLOR_BG, width=22,
                 anchor="w").grid(row=row, column=0, sticky="w", pady=5)
        tk.Entry(parent, textvariable=var, font=(FONT, 11),
                 width=35).grid(row=row, column=1, pady=5)

    def _add_combo(self, parent, row, label, var, values):
        tk.Label(parent, text=label, font=(FONT, 11),
                 bg=COLOR_BG, width=22,
                 anchor="w").grid(row=row, column=0, sticky="w", pady=5)
        ttk.Combobox(parent, textvariable=var, values=values,
                     state="readonly", font=(FONT, 11),
                     width=33).grid(row=row, column=1, pady=5)

    def _fill_from_db(self):
        order = self.db.get_order_by_id(self.order_id)
        if not order:
            messagebox.showerror("Ошибка", "Заказ не найден.")
            self.destroy()
            return
        self._article_var.set(order["article"])
        self._date_var.set(order["order_date"] or "")
        self._delivery_var.set(order["delivery_date"] or "")

        for s in self._statuses:
            if s["id"] == order["status_id"]:
                self._status_var.set(s["name"])
                break
        for p in self._points:
            if p["id"] == order["pickup_point_id"]:
                self._point_var.set(p["address"])
                break

    def _on_save(self):
        errors = []
        if not self._article_var.get().strip():
            errors.append("Введите артикул заказа.")
        if not self._status_var.get():
            errors.append("Выберите статус заказа.")
        if not self._point_var.get():
            errors.append("Выберите адрес пункта выдачи.")
        if not self._date_var.get().strip():
            errors.append("Введите дату заказа.")
        if errors:
            messagebox.showerror(
                "Ошибки заполнения",
                "\n".join(f"• {e}" for e in errors),
            )
            return

        article = self._article_var.get().strip()
        status_id = self._status_map[self._status_var.get()]
        point_id = self._point_map[self._point_var.get()]
        odate = self._date_var.get().strip()
        ddate = self._delivery_var.get().strip()

        if self.order_id:
            self.db.update_order(self.order_id, article,
                                 status_id, point_id,
                                 odate, ddate)
            messagebox.showinfo("Сохранено", "Заказ обновлён.")
        else:
            self.db.add_order(article, status_id, point_id,
                              odate, ddate)
            messagebox.showinfo("Добавлено", "Заказ добавлен.")

        self.on_save()
        self.destroy()
