BEGIN TRANSACTION;
CREATE TABLE category (
            id   INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        );
INSERT INTO "category" VALUES(1,'Игровой набор');
INSERT INTO "category" VALUES(2,'Конструктор');
INSERT INTO "category" VALUES(3,'Детский музыкальный инструмент');
INSERT INTO "category" VALUES(4,'Машинка');
CREATE TABLE manufacturer (
            id   INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        );
INSERT INTO "manufacturer" VALUES(1,'ABSпластик');
INSERT INTO "manufacturer" VALUES(2,'BambiniFelici');
INSERT INTO "manufacturer" VALUES(3,'Junion');
CREATE TABLE `order` (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            article_list    TEXT,
            order_date      TEXT,
            delivery_date   TEXT,
            pickup_point_id INTEGER REFERENCES pickup_point(id),
            client_name     TEXT,
            order_code      TEXT,
            status          TEXT DEFAULT 'Новый'
        );
INSERT INTO "order" VALUES(1,'PMEZMH, 2, BPV4MM, 2','2025-02-27','2025-04-20',1,'Степанов Михаил Артёмович','901','Завершен');
INSERT INTO "order" VALUES(2,'JVL42J, 1, F895RB, 1','2024-09-28','2025-04-21',11,'Ворсин Петр Евгеньевич','902','Завершен');
INSERT INTO "order" VALUES(3,'3XBOTN, 10, 3L7RCZ, 10','2025-03-21','2025-04-22',2,'Старикова Елена Павловна','903','Завершен');
INSERT INTO "order" VALUES(4,'S72AM3, 5, 2G3280, 4','2025-02-20','2025-04-23',11,'Сазонов Руслан Германович','904','Завершен');
INSERT INTO "order" VALUES(5,'MIO8YV, 2, UER2QD, 2','2025-03-17','2025-04-24',2,'Степанов Михаил Артёмович','905','Завершен');
INSERT INTO "order" VALUES(6,'PMEZMH, 2, BPV4MM, 2','2025-03-01','2025-04-25',15,'Ворсин Петр Евгеньевич','906','Завершен');
INSERT INTO "order" VALUES(7,'JVL42J, 1, F895RB, 1','30.02.2025','2025-04-26',3,'Старикова Елена Павловна','907','Завершен');
INSERT INTO "order" VALUES(8,'3XBOTN, 10, 3L7RCZ, 10','2025-03-31','2025-04-27',19,'Сазонов Руслан Германович','908','Новый ');
INSERT INTO "order" VALUES(9,'S72AM3, 5, 2G3280, 4','2025-04-02','2025-04-28',5,'Старикова Елена Павловна','909','Новый ');
INSERT INTO "order" VALUES(10,'MIO8YV, 2, UER2QD, 2','2025-04-03','2025-04-29',19,'Сазонов Руслан Германович','910','Новый ');
CREATE TABLE pickup_point (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            address TEXT NOT NULL
        );
INSERT INTO "pickup_point" VALUES(1,'420151, г. Лесной, ул. Вишневая, 32');
INSERT INTO "pickup_point" VALUES(2,'125061, г. Лесной, ул. Подгорная, 8');
INSERT INTO "pickup_point" VALUES(3,'630370, г. Лесной, ул. Шоссейная, 24');
INSERT INTO "pickup_point" VALUES(4,'400562, г. Лесной, ул. Зеленая, 32');
INSERT INTO "pickup_point" VALUES(5,'614510, г. Лесной, ул. Маяковского, 47');
INSERT INTO "pickup_point" VALUES(6,'410542, г. Лесной, ул. Светлая, 46');
INSERT INTO "pickup_point" VALUES(7,'620839, г. Лесной, ул. Цветочная, 8');
INSERT INTO "pickup_point" VALUES(8,'443890, г. Лесной, ул. Коммунистическая, 1');
INSERT INTO "pickup_point" VALUES(9,'603379, г. Лесной, ул. Спортивная, 46');
INSERT INTO "pickup_point" VALUES(10,'603721, г. Лесной, ул. Гоголя, 41');
INSERT INTO "pickup_point" VALUES(11,'410172, г. Лесной, ул. Северная, 13');
INSERT INTO "pickup_point" VALUES(12,'614611, г. Лесной, ул. Молодежная, 50');
INSERT INTO "pickup_point" VALUES(13,'454311, г.Лесной, ул. Новая, 19');
INSERT INTO "pickup_point" VALUES(14,'660007, г.Лесной, ул. Октябрьская, 19');
INSERT INTO "pickup_point" VALUES(15,'603036, г. Лесной, ул. Садовая, 4');
INSERT INTO "pickup_point" VALUES(16,'394060, г.Лесной, ул. Фрунзе, 43');
INSERT INTO "pickup_point" VALUES(17,'410661, г. Лесной, ул. Школьная, 50');
INSERT INTO "pickup_point" VALUES(18,'625590, г. Лесной, ул. Коммунистическая, 20');
INSERT INTO "pickup_point" VALUES(19,'625683, г. Лесной, ул. 8 Марта');
INSERT INTO "pickup_point" VALUES(20,'450983, г.Лесной, ул. Комсомольская, 26');
INSERT INTO "pickup_point" VALUES(21,'394782, г. Лесной, ул. Чехова, 3');
INSERT INTO "pickup_point" VALUES(22,'603002, г. Лесной, ул. Дзержинского, 28');
INSERT INTO "pickup_point" VALUES(23,'450558, г. Лесной, ул. Набережная, 30');
INSERT INTO "pickup_point" VALUES(24,'344288, г. Лесной, ул. Чехова, 1');
INSERT INTO "pickup_point" VALUES(25,'614164, г.Лесной,  ул. Степная, 30');
INSERT INTO "pickup_point" VALUES(26,'394242, г. Лесной, ул. Коммунистическая, 43');
INSERT INTO "pickup_point" VALUES(27,'660540, г. Лесной, ул. Солнечная, 25');
INSERT INTO "pickup_point" VALUES(28,'125837, г. Лесной, ул. Шоссейная, 40');
INSERT INTO "pickup_point" VALUES(29,'125703, г. Лесной, ул. Партизанская, 49');
INSERT INTO "pickup_point" VALUES(30,'625283, г. Лесной, ул. Победы, 46');
INSERT INTO "pickup_point" VALUES(31,'614753, г. Лесной, ул. Полевая, 35');
INSERT INTO "pickup_point" VALUES(32,'426030, г. Лесной, ул. Маяковского, 44');
INSERT INTO "pickup_point" VALUES(33,'450375, г. Лесной ул. Клубная, 44');
INSERT INTO "pickup_point" VALUES(34,'625560, г. Лесной, ул. Некрасова, 12');
INSERT INTO "pickup_point" VALUES(35,'630201, г. Лесной, ул. Комсомольская, 17');
INSERT INTO "pickup_point" VALUES(36,'190949, г. Лесной, ул. Мичурина, 26');
INSERT INTO "pickup_point" VALUES(37,'420151, г. Лесной, ул. Вишневая, 32');
INSERT INTO "pickup_point" VALUES(38,'125061, г. Лесной, ул. Подгорная, 8');
INSERT INTO "pickup_point" VALUES(39,'630370, г. Лесной, ул. Шоссейная, 24');
INSERT INTO "pickup_point" VALUES(40,'400562, г. Лесной, ул. Зеленая, 32');
INSERT INTO "pickup_point" VALUES(41,'614510, г. Лесной, ул. Маяковского, 47');
INSERT INTO "pickup_point" VALUES(42,'410542, г. Лесной, ул. Светлая, 46');
INSERT INTO "pickup_point" VALUES(43,'620839, г. Лесной, ул. Цветочная, 8');
INSERT INTO "pickup_point" VALUES(44,'443890, г. Лесной, ул. Коммунистическая, 1');
INSERT INTO "pickup_point" VALUES(45,'603379, г. Лесной, ул. Спортивная, 46');
INSERT INTO "pickup_point" VALUES(46,'603721, г. Лесной, ул. Гоголя, 41');
INSERT INTO "pickup_point" VALUES(47,'410172, г. Лесной, ул. Северная, 13');
INSERT INTO "pickup_point" VALUES(48,'614611, г. Лесной, ул. Молодежная, 50');
INSERT INTO "pickup_point" VALUES(49,'454311, г.Лесной, ул. Новая, 19');
INSERT INTO "pickup_point" VALUES(50,'660007, г.Лесной, ул. Октябрьская, 19');
INSERT INTO "pickup_point" VALUES(51,'603036, г. Лесной, ул. Садовая, 4');
INSERT INTO "pickup_point" VALUES(52,'394060, г.Лесной, ул. Фрунзе, 43');
INSERT INTO "pickup_point" VALUES(53,'410661, г. Лесной, ул. Школьная, 50');
INSERT INTO "pickup_point" VALUES(54,'625590, г. Лесной, ул. Коммунистическая, 20');
INSERT INTO "pickup_point" VALUES(55,'625683, г. Лесной, ул. 8 Марта');
INSERT INTO "pickup_point" VALUES(56,'450983, г.Лесной, ул. Комсомольская, 26');
INSERT INTO "pickup_point" VALUES(57,'394782, г. Лесной, ул. Чехова, 3');
INSERT INTO "pickup_point" VALUES(58,'603002, г. Лесной, ул. Дзержинского, 28');
INSERT INTO "pickup_point" VALUES(59,'450558, г. Лесной, ул. Набережная, 30');
INSERT INTO "pickup_point" VALUES(60,'344288, г. Лесной, ул. Чехова, 1');
INSERT INTO "pickup_point" VALUES(61,'614164, г.Лесной,  ул. Степная, 30');
INSERT INTO "pickup_point" VALUES(62,'394242, г. Лесной, ул. Коммунистическая, 43');
INSERT INTO "pickup_point" VALUES(63,'660540, г. Лесной, ул. Солнечная, 25');
INSERT INTO "pickup_point" VALUES(64,'125837, г. Лесной, ул. Шоссейная, 40');
INSERT INTO "pickup_point" VALUES(65,'125703, г. Лесной, ул. Партизанская, 49');
INSERT INTO "pickup_point" VALUES(66,'625283, г. Лесной, ул. Победы, 46');
INSERT INTO "pickup_point" VALUES(67,'614753, г. Лесной, ул. Полевая, 35');
INSERT INTO "pickup_point" VALUES(68,'426030, г. Лесной, ул. Маяковского, 44');
INSERT INTO "pickup_point" VALUES(69,'450375, г. Лесной ул. Клубная, 44');
INSERT INTO "pickup_point" VALUES(70,'625560, г. Лесной, ул. Некрасова, 12');
INSERT INTO "pickup_point" VALUES(71,'630201, г. Лесной, ул. Комсомольская, 17');
INSERT INTO "pickup_point" VALUES(72,'190949, г. Лесной, ул. Мичурина, 26');
CREATE TABLE product (
            id           INTEGER PRIMARY KEY AUTOINCREMENT,
            article      TEXT    NOT NULL UNIQUE,
            name         TEXT    NOT NULL,
            unit         TEXT    NOT NULL DEFAULT 'шт.',
            price        REAL    NOT NULL CHECK(price >= 0),
            supplier_id  INTEGER REFERENCES supplier(id),
            manufacturer_id INTEGER REFERENCES manufacturer(id),
            category_id  INTEGER REFERENCES category(id),
            discount     REAL    NOT NULL DEFAULT 0 CHECK(discount >= 0 AND discount <= 100),
            quantity     INTEGER NOT NULL DEFAULT 0 CHECK(quantity >= 0),
            description  TEXT,
            image        TEXT
        );
INSERT INTO "product" VALUES(1,'PMEZMH','Детский игровой набор машинок Щенячий патруль / Dogs mini . 9 героев + 9 инерфионных машинок','шт.',1414.0,1,1,1,22.0,50,'Детский набор машинок с героями мультсериала «Щенячий патруль» подойдет как для мальчиков, так и для девочек. В детский набор входит 9 фигурок щенков спасателей. ','1.jpg');
INSERT INTO "product" VALUES(2,'BPV4MM','Конструктор Гарри Поттер Сова Букля 630 деталей совместим с lego harry potter, лего совместимый)','шт.',771.0,2,1,2,15.0,26,'Коллекционная модель Букля состоит из множества потрясающих элементов, а также специального механизма внутри. С его помощью можно плавно поднимать-опускать крылья птицы.','2.jpg');
INSERT INTO "product" VALUES(3,'JVL42J','Музыкальные инструменты для детей, ксилофон, барабаны, развивающие игрушки, игрушки для детей','шт.',2750.0,2,2,3,15.0,0,'Откройте мир музыки для вашего ребенка с этой уникальной игрушкой! Это многофункциональное музыкальное чудо объединяет в себе всё, что нужно для творческого развития.','3.jpg');
INSERT INTO "product" VALUES(4,'F895RB','Машинка игрушка диско шар светящаяся музыкальная','шт.',368.0,3,1,4,6.0,7,'Светящаяся музыкальная машина с диско шаром переливается разными цветами, играет ритмичные мелодии, объезжает препятствия и крутится, поэтому с ней точно не будет скучно.','4.jpg');
INSERT INTO "product" VALUES(5,'3XBOTN','Игровой набор Hot Wheels Action Loop Cyclone Challenge Track, с машинкой и удобным хранением, HTK16','шт.',3426.0,3,2,1,10.0,21,'Игровой набор Hot Wheels Action Loop Cyclone Challenge Track - это уникальная игра, которая позволит вам испытать себя и своих друзей в скорости и ловкости. Этот набор состоит из металлической дорожки с циклоном, которая создает потрясающий эффект и добавляет дополнительную сложность в игру.','5.jpg');
INSERT INTO "product" VALUES(6,'3L7RCZ','Игровой набор с деревянными машинками Стройплощадка Кран-Паркс, Junion','шт.',7400.0,3,3,1,15.0,0,'Игровой набор «Стройплощадка Кран-Паркс Junion» — это большая игрушечная парковка с деревянными машинками и настоящим подъёмным краном, придуманная в Яндексе настоящими родителями.','6.jpg');
INSERT INTO "product" VALUES(7,'S72AM3','Синтезатор детский с микрофоном 61 клавиша','шт.',1749.0,4,3,3,10.0,35,'Откройте для ребенка дверь в мир музыки с детским синтезатором! Этот компактный инструмент с микрофоном станет верным другом для юных музыкантов, помогая им развивать творческий потенциал и получать удовольствие от игры.','7.jpg');
INSERT INTO "product" VALUES(8,'2G3280','Деревянный игровой набор JUNION Стройплощадка "Кран-Паркс" с подъёмным, строительным краном и машинками, 18 предметов, подвижные элементы','шт.',1624.0,5,3,1,9.0,20,'Игровой набор «Стройплощадка Кран-Паркс Junion» — это большая игрушечная парковка с деревянными машинками и настоящим подъёмным краном, придуманная в Яндексе настоящими родителями.','8.jpg');
INSERT INTO "product" VALUES(9,'MIO8YV','Музыкальная игрушка интерактивная Пульт, детский прорезыватель для малышей','шт.',305.0,5,2,3,9.0,31,'Музыкальная игрушка интерактивная Пульт, детский прорезыватель для малышей','9.jpg');
INSERT INTO "product" VALUES(10,'UER2QD','Большой набор опытов и экспериментов для детей 14 в 1','шт.',2506.0,5,2,1,8.0,27,'Большой набор опытов и экспериментов для детей 14 в 1','10.jpg');
CREATE TABLE supplier (
            id   INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        );
INSERT INTO "supplier" VALUES(1,'Pikeshop');
INSERT INTO "supplier" VALUES(2,'Playbig');
INSERT INTO "supplier" VALUES(3,'Knauf');
INSERT INTO "supplier" VALUES(4,'CHILITOY');
INSERT INTO "supplier" VALUES(5,'Vinylon');
CREATE TABLE user (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            role     TEXT    NOT NULL CHECK(role IN ('Администратор','Менеджер','Клиент')),
            full_name TEXT   NOT NULL,
            login    TEXT    NOT NULL UNIQUE,
            password TEXT    NOT NULL
        );
INSERT INTO "user" VALUES(1,'Администратор','Ворсин Петр Евгеньевич','94d5ous@gmail.com','uzWC67');
INSERT INTO "user" VALUES(2,'Администратор','Старикова Елена Павловна','uth4iz@mail.com','2L6KZG');
INSERT INTO "user" VALUES(3,'Администратор','Одинцов Серафим Артёмович','yzls62@outlook.com','JlFRCZ');
INSERT INTO "user" VALUES(4,'Менеджер','Михайлюк Анна Вячеславовна','1diph5e@tutanota.com','8ntwUp');
INSERT INTO "user" VALUES(5,'Менеджер','Ситдикова Елена Анатольевна','tjde7c@yahoo.com','YOyhfR');
INSERT INTO "user" VALUES(6,'Менеджер','Никифорова Весения Николаевна','wpmrc3do@tutanota.com','RSbvHv');
DELETE FROM "sqlite_sequence";
INSERT INTO "sqlite_sequence" VALUES('pickup_point',72);
INSERT INTO "sqlite_sequence" VALUES('user',20);
INSERT INTO "sqlite_sequence" VALUES('supplier',5);
INSERT INTO "sqlite_sequence" VALUES('manufacturer',3);
INSERT INTO "sqlite_sequence" VALUES('category',4);
INSERT INTO "sqlite_sequence" VALUES('product',20);
INSERT INTO "sqlite_sequence" VALUES('order',10);
COMMIT;
