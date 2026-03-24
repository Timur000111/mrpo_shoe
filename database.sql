PRAGMA foreign_keys = ON;

-- Роли пользователей
CREATE TABLE IF NOT EXISTS roles (
    id   INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);

-- Пользователи системы
CREATE TABLE IF NOT EXISTS users (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    login     TEXT NOT NULL UNIQUE,
    password  TEXT NOT NULL,
    full_name TEXT NOT NULL,
    role_id   INTEGER NOT NULL,
    FOREIGN KEY (role_id) REFERENCES roles(id)
);

-- Категории товаров
CREATE TABLE IF NOT EXISTS categories (
    id   INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);

-- Производители
CREATE TABLE IF NOT EXISTS manufacturers (
    id   INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);

-- Поставщики
CREATE TABLE IF NOT EXISTS suppliers (
    id   INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);

-- Товары
CREATE TABLE IF NOT EXISTS products (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    article         TEXT NOT NULL UNIQUE,
    name            TEXT NOT NULL,
    category_id     INTEGER NOT NULL,
    description     TEXT,
    manufacturer_id INTEGER NOT NULL,
    supplier_id     INTEGER NOT NULL,
    price           REAL    NOT NULL CHECK(price >= 0),
    unit            TEXT    NOT NULL DEFAULT 'шт.',
    stock_quantity  INTEGER NOT NULL DEFAULT 0 CHECK(stock_quantity >= 0),
    discount        REAL    NOT NULL DEFAULT 0 CHECK(discount >= 0 AND discount <= 100),
    image_path      TEXT,
    FOREIGN KEY (category_id)     REFERENCES categories(id),
    FOREIGN KEY (manufacturer_id) REFERENCES manufacturers(id),
    FOREIGN KEY (supplier_id)     REFERENCES suppliers(id)
);

-- Статусы заказов
CREATE TABLE IF NOT EXISTS order_statuses (
    id   INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);

-- Пункты выдачи
CREATE TABLE IF NOT EXISTS pickup_points (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    address TEXT NOT NULL UNIQUE
);

-- Заказы
CREATE TABLE IF NOT EXISTS orders (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    article          TEXT NOT NULL,
    status_id        INTEGER NOT NULL,
    pickup_point_id  INTEGER NOT NULL,
    order_date       TEXT,
    delivery_date    TEXT,
    FOREIGN KEY (status_id)       REFERENCES order_statuses(id),
    FOREIGN KEY (pickup_point_id) REFERENCES pickup_points(id)
);

-- Состав заказов (товары в заказе)
CREATE TABLE IF NOT EXISTS order_items (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id   INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity   INTEGER NOT NULL DEFAULT 1 CHECK(quantity > 0),
    FOREIGN KEY (order_id)   REFERENCES orders(id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(id)
);


-- ========================================
-- ИМПОРТ ДАННЫХ ИЗ ФАЙЛОВ
-- ========================================

-- Роли (из user_import.xlsx)
INSERT INTO roles (name) VALUES
    ('Администратор'),
    ('Менеджер'),
    ('Авторизированный клиент');

-- Пользователи (из user_import.xlsx)
INSERT INTO users (login, password, full_name, role_id) VALUES
    ('94d5ous@gmail.com',     'uzWC67', 'Никифорова Весения Николаевна', 1),
    ('uth4iz@mail.com',       '2L6KZG', 'Сазонов Руслан Германович',    1),
    ('yzls62@outlook.com',    'JlFRCZ', 'Одинцов Серафим Артёмович',     1),
    ('1diph5e@tutanota.com',  '8ntwUp', 'Степанов Михаил Артёмович',     2),
    ('tjde7c@yahoo.com',      'YOyhfR', 'Ворсин Петр Евгеньевич',       2),
    ('wpmrc3do@tutanota.com', 'RSbvHv', 'Старикова Елена Павловна',      2),
    ('5d4zbu@tutanota.com',   'rwVDh9', 'Михайлюк Анна Вячеславовна',   3),
    ('ptec8ym@yahoo.com',     'LdNyos', 'Ситдикова Елена Анатольевна',  3),
    ('1qz4kw@mail.com',       'gynQMT', 'Ворсин Петр Евгеньевич',       3),
    ('4np6se@mail.com',       'AtnDjr', 'Старикова Елена Павловна',      3);

-- Категории (из Tovar.xlsx)
INSERT INTO categories (name) VALUES
    ('Женская обувь'),
    ('Мужская обувь');

-- Производители (из Tovar.xlsx)
INSERT INTO manufacturers (name) VALUES
    ('Kari'),
    ('Marco Tozzi'),
    ('Рос'),
    ('Rieker'),
    ('Alessio Nesca'),
    ('CROSBY');

-- Поставщики (из Tovar.xlsx)
INSERT INTO suppliers (name) VALUES
    ('Kari'),
    ('Обувь для вас');

-- Статусы заказов (из Заказ_import.xlsx)
INSERT INTO order_statuses (name) VALUES
    ('Новый'),
    ('Завершен');

-- Пункты выдачи (из Пункты выдачи_import.xlsx, 36 адресов)
INSERT INTO pickup_points (address) VALUES
    ('420151, г. Лесной, ул. Вишневая, 32'),
    ('125061, г. Лесной, ул. Подгорная, 8'),
    ('630370, г. Лесной, ул. Шоссейная, 24'),
    ('400562, г. Лесной, ул. Зеленая, 32'),
    ('614510, г. Лесной, ул. Маяковского, 47'),
    ('410542, г. Лесной, ул. Светлая, 46'),
    ('620839, г. Лесной, ул. Цветочная, 8'),
    ('443890, г. Лесной, ул. Коммунистическая, 1'),
    ('603379, г. Лесной, ул. Спортивная, 46'),
    ('603721, г. Лесной, ул. Гоголя, 41'),
    ('410172, г. Лесной, ул. Северная, 13'),
    ('614611, г. Лесной, ул. Молодежная, 50'),
    ('454311, г.Лесной, ул. Новая, 19'),
    ('660007, г.Лесной, ул. Октябрьская, 19'),
    ('603036, г. Лесной, ул. Садовая, 4'),
    ('394060, г.Лесной, ул. Фрунзе, 43'),
    ('410661, г. Лесной, ул. Школьная, 50'),
    ('625590, г. Лесной, ул. Коммунистическая, 20'),
    ('625683, г. Лесной, ул. 8 Марта'),
    ('450983, г.Лесной, ул. Комсомольская, 26'),
    ('394782, г. Лесной, ул. Чехова, 3'),
    ('603002, г. Лесной, ул. Дзержинского, 28'),
    ('450558, г. Лесной, ул. Набережная, 30'),
    ('344288, г. Лесной, ул. Чехова, 1'),
    ('614164, г.Лесной, ул. Степная, 30'),
    ('394242, г. Лесной, ул. Коммунистическая, 43'),
    ('660540, г. Лесной, ул. Солнечная, 25'),
    ('125837, г. Лесной, ул. Шоссейная, 40'),
    ('125703, г. Лесной, ул. Партизанская, 49'),
    ('625283, г. Лесной, ул. Победы, 46'),
    ('614753, г. Лесной, ул. Полевая, 35'),
    ('426030, г. Лесной, ул. Маяковского, 44'),
    ('450375, г. Лесной ул. Клубная, 44'),
    ('625560, г. Лесной, ул. Некрасова, 12'),
    ('630201, г. Лесной, ул. Комсомольская, 17'),
    ('190949, г. Лесной, ул. Мичурина, 26');

-- Товары (из Tovar.xlsx, 30 позиций; первые 10 с фото, остальные — заглушка)
INSERT INTO products (article, name, category_id, description, manufacturer_id,
                      supplier_id, price, unit, stock_quantity, discount, image_path) VALUES
    ('А112Т4','Ботинки',     1,'Женские Ботинки демисезонные kari',                                                1,1,4990, 'шт.',6, 3, 'assets/products/5.jpg'),
    ('F635R4','Ботинки',     1,'Ботинки Marco Tozzi женские демисезонные, размер 39, цвет бежевый',                2,2,3244, 'шт.',13,2, 'assets/products/10.jpg'),
    ('H782T5','Туфли',       2,'Туфли kari мужские классика MYZ21AW-450A, размер 43, цвет: черный',                1,1,4499, 'шт.',5, 4, 'assets/products/1.jpg'),
    ('G783F5','Ботинки',     2,'Мужские ботинки Рос-Обувь кожаные с натуральным мехом',                            3,1,5900, 'шт.',8, 2, 'assets/products/7.jpg'),
    ('J384T6','Ботинки',     2,'B3430/14 Полуботинки мужские Rieker',                                              4,2,3800, 'шт.',16,2, 'assets/products/2.jpg'),
    ('D572U8','Кроссовки',   2,'129615-4 Кроссовки мужские',                                                       3,2,4100, 'шт.',6, 3, 'assets/products/3.jpg'),
    ('F572H7','Туфли',       1,'Туфли Marco Tozzi женские летние, размер 39, цвет черный',                          2,1,2700, 'шт.',14,2, 'assets/products/4.jpg'),
    ('D329H3','Полуботинки', 1,'Полуботинки Alessio Nesca женские 3-30797-47, размер 37, цвет: бордовый',          5,2,1890, 'шт.',4, 4, 'assets/products/8.jpg'),
    ('B320R5','Туфли',       1,'Туфли Rieker женские демисезонные, размер 41, цвет коричневый',                     4,1,4300, 'шт.',6, 2, 'assets/products/6.jpg'),
    ('G432E4','Туфли',       1,'Туфли kari женские TR-YR-413017, размер 37, цвет: черный',                          1,1,2800, 'шт.',15,3, 'assets/products/9.jpg'),
    ('S213E3','Полуботинки', 2,'407700/01-01 Полуботинки мужские CROSBY',                                           6,2,2156, 'шт.',6, 3, NULL),
    ('E482R4','Полуботинки', 1,'Полуботинки kari женские MYZ20S-149, размер 41, цвет: черный',                      1,1,1800, 'шт.',14,2, NULL),
    ('S634B5','Кеды',        2,'Кеды Caprice мужские демисезонные, размер 42, цвет черный',                          6,2,5500, 'шт.',0, 3, NULL),
    ('K345R4','Полуботинки', 2,'407700/01-02 Полуботинки мужские CROSBY',                                           6,2,2100, 'шт.',3, 2, NULL),
    ('O754F4','Туфли',       1,'Туфли женские демисезонные Rieker артикул 55073-68/37',                             4,2,5400, 'шт.',18,4, NULL),
    ('G531F4','Ботинки',     1,'Ботинки женские зимние ROMER арт. 893167-01 Черный',                                1,1,6600, 'шт.',9, 12,NULL),
    ('J542F5','Тапочки',     2,'Тапочки мужские Арт.70701-55-67син р.41',                                           1,1,500,  'шт.',0, 13,NULL),
    ('B431R5','Ботинки',     2,'Мужские кожаные ботинки/мужские ботинки',                                           4,2,2700, 'шт.',5, 2, NULL),
    ('P764G4','Туфли',       1,'Туфли женские, ARGO, размер 38',                                                    6,1,6800, 'шт.',15,15,NULL),
    ('C436G5','Ботинки',     1,'Ботинки женские, ARGO, размер 40',                                                  5,1,10200,'шт.',9, 15,NULL),
    ('F427R5','Ботинки',     1,'Ботинки на молнии с декоративной пряжкой FRAU',                                     4,2,11800,'шт.',11,15,NULL),
    ('N457T5','Полуботинки', 1,'Полуботинки Ботинки черные зимние, мех',                                             6,1,4600, 'шт.',13,3, NULL),
    ('D364R4','Туфли',       1,'Туфли Luiza Belly женские Kate-lazo черные из натуральной замши',                    1,1,12400,'шт.',5, 16,NULL),
    ('S326R5','Тапочки',     2,'Мужские кожаные тапочки Профиль С.Дали',                                            6,2,9900, 'шт.',15,17,NULL),
    ('L754R4','Полуботинки', 1,'Полуботинки kari женские WB2020SS-26, размер 38, цвет: черный',                     1,1,1700, 'шт.',7, 2, NULL),
    ('M542T5','Кроссовки',   2,'Кроссовки мужские TOFA',                                                            4,2,2800, 'шт.',3, 18,NULL),
    ('D268G5','Туфли',       1,'Туфли Rieker женские демисезонные, размер 36, цвет коричневый',                     4,2,4399, 'шт.',12,3, NULL),
    ('T324F5','Сапоги',      1,'Сапоги замша Цвет: синий',                                                          6,1,4699, 'шт.',5, 2, NULL),
    ('K358H6','Тапочки',     2,'Тапочки мужские син р.41',                                                          4,1,599,  'шт.',2, 20,NULL),
    ('H535R5','Ботинки',     1,'Женские Ботинки демисезонные',                                                      4,2,2300, 'шт.',7, 2, NULL);

-- Заказы (из Заказ_import.xlsx)
INSERT INTO orders (article, status_id, pickup_point_id,
                    order_date, delivery_date) VALUES
    ('А112Т4, 2, F635R4, 2',    2, 1,  '2025-02-27','2025-04-20'),
    ('H782T5, 1, G783F5, 1',    2, 11, '2022-09-28','2025-04-21'),
    ('J384T6, 10, D572U8, 10',  2, 2,  '2025-03-21','2025-04-22'),
    ('F572H7, 5, D329H3, 4',    2, 11, '2025-02-20','2025-04-23'),
    ('А112Т4, 2, F635R4, 2',    2, 2,  '2025-03-17','2025-04-24'),
    ('H782T5, 1, G783F5, 1',    2, 15, '2025-03-01','2025-04-25'),
    ('J384T6, 10, D572U8, 10',  2, 3,  '2025-02-30','2025-04-26'),
    ('F572H7, 5, D329H3, 4',    1, 19, '2025-03-31','2025-04-27'),
    ('B320R5, 5, G432E4, 1',    1, 5,  '2025-04-02','2025-04-28'),
    ('S213E3, 5, E482R4, 5',    1, 19, '2025-04-03','2025-04-29');

-- Состав заказов (из Заказ_import.xlsx)
INSERT INTO order_items (order_id, product_id, quantity) VALUES
    (1,1,2),(1,2,2),(2,3,1),(2,4,1),(3,5,10),(3,6,10),
    (4,7,5),(4,8,4),(5,1,2),(5,2,2),(6,3,1),(6,4,1),
    (7,5,10),(7,6,10),(8,7,5),(8,8,4),(9,9,5),(9,10,1),
    (10,11,5),(10,12,5);
