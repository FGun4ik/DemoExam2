import os
from flask import (Flask, render_template, request, redirect, url_for,
                   flash, session, send_from_directory, jsonify)
from flask_login import (LoginManager, UserMixin, login_user, logout_user,
                         login_required, current_user)
from PIL import Image
from models import get_db, init_db

app = Flask(__name__)
app.secret_key = 'mirigr_secret_2024'
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), 'uploads')
app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024  # 10 МБ

login_manager = LoginManager(app)
login_manager.login_view = 'login'

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def save_image(file):
    ext = file.filename.rsplit('.', 1)[1].lower()
    filename = f"{os.urandom(8).hex()}.{ext}"
    path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    img = Image.open(file)
    img = img.resize((300, 200), Image.LANCZOS)
    img.save(path)
    return filename


class User(UserMixin):
    def __init__(self, row):
        self.id = row['id']
        self.role = row['role']
        self.full_name = row['full_name']
        self.login_name = row['login']

    def is_admin(self):
        return self.role == 'Администратор'

    def is_manager(self):
        return self.role == 'Менеджер'

    def is_client(self):
        return self.role == 'Клиент'

    def can_filter(self):
        return self.role in ('Менеджер', 'Администратор')

    def can_manage_products(self):
        return self.role == 'Администратор'

    def can_view_orders(self):
        return self.role in ('Менеджер', 'Администратор')

    def can_manage_orders(self):
        return self.role == 'Администратор'


@login_manager.user_loader
def load_user(user_id):
    conn = get_db()
    row = conn.execute("SELECT * FROM user WHERE id = ?", (user_id,)).fetchone()
    conn.close()
    return User(row) if row else None



@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        login_val = request.form.get('login', '').strip()
        password = request.form.get('password', '').strip()

        conn = get_db()
        row = conn.execute(
            "SELECT * FROM user WHERE login = ? AND password = ?",
            (login_val, password)
        ).fetchone()
        conn.close()

        if row:
            user = User(row)
            login_user(user)
            return redirect(url_for('products'))
        else:
            flash('Неверный логин или пароль', 'danger')

    return render_template('login.html')


@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('login'))


@app.route('/guest')
def guest():
    return redirect(url_for('products'))



def build_product_query(search='', supplier_id=None, sort='', direction='asc'):
    sql = """
        SELECT p.id, p.article, p.name, p.unit, p.price, p.discount,
               p.quantity, p.description, p.image,
               s.name AS supplier, m.name AS manufacturer, c.name AS category
        FROM product p
        LEFT JOIN supplier s ON p.supplier_id = s.id
        LEFT JOIN manufacturer m ON p.manufacturer_id = m.id
        LEFT JOIN category c ON p.category_id = c.id
        WHERE 1=1
    """
    params = []

    if search:
        sql += """ AND (
            p.name LIKE ? OR p.article LIKE ? OR p.description LIKE ?
            OR s.name LIKE ? OR m.name LIKE ? OR c.name LIKE ?
        )"""
        term = f'%{search}%'
        params.extend([term] * 6)

    if supplier_id:
        sql += " AND p.supplier_id = ?"
        params.append(supplier_id)

    sort_map = {
        'quantity': 'p.quantity',
        'price': 'p.price',
        'name': 'p.name',
    }
    if sort in sort_map:
        dir_sql = 'ASC' if direction == 'asc' else 'DESC'
        sql += f" ORDER BY {sort_map[sort]} {dir_sql}"

    return sql, params


@app.route('/products')
def products():
    can_filter = current_user.is_authenticated and current_user.can_filter()

    search = request.args.get('search', '').strip() if can_filter else ''
    supplier_id = request.args.get('supplier_id', '') if can_filter else ''
    sort = request.args.get('sort', '') if can_filter else ''
    direction = request.args.get('direction', 'asc') if can_filter else 'asc'

    supplier_id_val = int(supplier_id) if supplier_id else None

    sql, params = build_product_query(search, supplier_id_val, sort, direction)

    conn = get_db()
    rows = conn.execute(sql, params).fetchall()
    suppliers = conn.execute("SELECT * FROM supplier ORDER BY name").fetchall()
    conn.close()

    return render_template('products.html',
                           products=rows,
                           suppliers=suppliers,
                           search=search,
                           supplier_id=supplier_id,
                           sort=sort,
                           direction=direction,
                           can_filter=can_filter)


@app.route('/products/data')
def products_data():
    can_filter = current_user.is_authenticated and current_user.can_filter()
    if not can_filter:
        return jsonify([])

    search = request.args.get('search', '').strip()
    supplier_id = request.args.get('supplier_id', '')
    sort = request.args.get('sort', '')
    direction = request.args.get('direction', 'asc')

    supplier_id_val = int(supplier_id) if supplier_id else None
    sql, params = build_product_query(search, supplier_id_val, sort, direction)

    conn = get_db()
    rows = conn.execute(sql, params).fetchall()
    conn.close()

    result = []
    for r in rows:
        result.append({
            'id': r['id'],
            'article': r['article'],
            'name': r['name'],
            'unit': r['unit'],
            'price': r['price'],
            'discount': r['discount'],
            'quantity': r['quantity'],
            'description': r['description'],
            'image': r['image'],
            'supplier': r['supplier'],
            'manufacturer': r['manufacturer'],
            'category': r['category'],
        })
    return jsonify(result)



@app.route('/products/add', methods=['GET', 'POST'])
@login_required
def product_add():
    if not current_user.can_manage_products():
        flash('Доступ запрещён', 'danger')
        return redirect(url_for('products'))

    conn = get_db()
    categories = conn.execute("SELECT * FROM category ORDER BY name").fetchall()
    suppliers = conn.execute("SELECT * FROM supplier ORDER BY name").fetchall()
    manufacturers = conn.execute("SELECT * FROM manufacturer ORDER BY name").fetchall()

    row = conn.execute("SELECT MAX(id) as max_id FROM product").fetchone()
    next_id = (row['max_id'] or 0) + 1

    if request.method == 'POST':
        errors = _validate_product_form(request.form)
        if errors:
            for e in errors:
                flash(e, 'danger')
        else:
            image_filename = None
            file = request.files.get('image')
            if file and file.filename and allowed_file(file.filename):
                image_filename = save_image(file)

            _insert_product(conn, request.form, image_filename)
            conn.commit()
            flash('Товар успешно добавлен', 'success')
            conn.close()
            return redirect(url_for('products'))

    conn.close()
    return render_template('product_form.html',
                           product=None,
                           categories=categories,
                           suppliers=suppliers,
                           manufacturers=manufacturers,
                           next_id=next_id,
                           title='Добавление товара')


@app.route('/products/edit/<int:product_id>', methods=['GET', 'POST'])
@login_required
def product_edit(product_id):
    if not current_user.can_manage_products():
        flash('Доступ запрещён', 'danger')
        return redirect(url_for('products'))

    conn = get_db()
    product = conn.execute("""
        SELECT p.*, s.name AS supplier_name, m.name AS manufacturer_name, c.name AS category_name
        FROM product p
        LEFT JOIN supplier s ON p.supplier_id = s.id
        LEFT JOIN manufacturer m ON p.manufacturer_id = m.id
        LEFT JOIN category c ON p.category_id = c.id
        WHERE p.id = ?
    """, (product_id,)).fetchone()

    if not product:
        flash('Товар не найден', 'danger')
        conn.close()
        return redirect(url_for('products'))

    categories = conn.execute("SELECT * FROM category ORDER BY name").fetchall()
    suppliers = conn.execute("SELECT * FROM supplier ORDER BY name").fetchall()
    manufacturers = conn.execute("SELECT * FROM manufacturer ORDER BY name").fetchall()

    if request.method == 'POST':
        errors = _validate_product_form(request.form)
        if errors:
            for e in errors:
                flash(e, 'danger')
        else:
            image_filename = product['image']
            file = request.files.get('image')
            if file and file.filename and allowed_file(file.filename):
                if image_filename:
                    old_path = os.path.join(app.config['UPLOAD_FOLDER'], image_filename)
                    if os.path.exists(old_path):
                        os.remove(old_path)
                image_filename = save_image(file)

            _update_product(conn, product_id, request.form, image_filename)
            conn.commit()
            flash('Товар успешно обновлён', 'success')
            conn.close()
            return redirect(url_for('products'))

    conn.close()
    return render_template('product_form.html',
                           product=product,
                           categories=categories,
                           suppliers=suppliers,
                           manufacturers=manufacturers,
                           next_id=None,
                           title=f'Редактирование товара: {product["name"]}')


@app.route('/products/delete/<int:product_id>', methods=['POST'])
@login_required
def product_delete(product_id):
    if not current_user.can_manage_products():
        flash('Доступ запрещён', 'danger')
        return redirect(url_for('products'))

    conn = get_db()
    product = conn.execute("SELECT * FROM product WHERE id = ?", (product_id,)).fetchone()
    if not product:
        flash('Товар не найден', 'danger')
        conn.close()
        return redirect(url_for('products'))

    article = product['article']
    orders_with = conn.execute(
        "SELECT id FROM `order` WHERE article_list LIKE ?",
        (f'%{article}%',)
    ).fetchall()

    if orders_with:
        flash(f'Нельзя удалить товар «{product["name"]}»: он присутствует в заказах.', 'danger')
        conn.close()
        return redirect(url_for('products'))

    if product['image']:
        img_path = os.path.join(app.config['UPLOAD_FOLDER'], product['image'])
        if os.path.exists(img_path):
            os.remove(img_path)

    conn.execute("DELETE FROM product WHERE id = ?", (product_id,))
    conn.commit()
    conn.close()
    flash('Товар удалён', 'success')
    return redirect(url_for('products'))


@app.route('/orders')
@login_required
def orders():
    if not current_user.can_view_orders():
        flash('Доступ запрещён', 'danger')
        return redirect(url_for('products'))

    conn = get_db()
    rows = conn.execute("""
        SELECT o.*, pp.address AS pickup_address
        FROM `order` o
        LEFT JOIN pickup_point pp ON o.pickup_point_id = pp.id
        ORDER BY o.id DESC
    """).fetchall()
    conn.close()
    return render_template('orders.html', orders=rows)


@app.route('/orders/add', methods=['GET', 'POST'])
@login_required
def order_add():
    if not current_user.can_manage_orders():
        flash('Доступ запрещён', 'danger')
        return redirect(url_for('orders'))

    conn = get_db()
    pickup_points = conn.execute("SELECT * FROM pickup_point").fetchall()
    statuses = ['Новый', 'Обработан', 'В пути', 'Выдан', 'Отменён']

    if request.method == 'POST':
        article_list = request.form.get('article_list', '').strip()
        order_date = request.form.get('order_date', '').strip()
        delivery_date = request.form.get('delivery_date', '').strip()
        pickup_point_id = request.form.get('pickup_point_id', '')
        client_name = request.form.get('client_name', '').strip()
        order_code = request.form.get('order_code', '').strip()
        status = request.form.get('status', 'Новый')

        conn.execute("""
            INSERT INTO `order`
                (article_list, order_date, delivery_date, pickup_point_id,
                 client_name, order_code, status)
            VALUES (?,?,?,?,?,?,?)
        """, (article_list, order_date, delivery_date,
              int(pickup_point_id) if pickup_point_id else None,
              client_name, order_code, status))
        conn.commit()
        conn.close()
        flash('Заказ добавлен', 'success')
        return redirect(url_for('orders'))

    conn.close()
    return render_template('order_form.html',
                           order=None,
                           pickup_points=pickup_points,
                           statuses=statuses,
                           title='Добавление заказа')


@app.route('/orders/edit/<int:order_id>', methods=['GET', 'POST'])
@login_required
def order_edit(order_id):
    if not current_user.can_manage_orders():
        flash('Доступ запрещён', 'danger')
        return redirect(url_for('orders'))

    conn = get_db()
    order = conn.execute("SELECT * FROM `order` WHERE id = ?", (order_id,)).fetchone()
    if not order:
        flash('Заказ не найден', 'danger')
        conn.close()
        return redirect(url_for('orders'))

    pickup_points = conn.execute("SELECT * FROM pickup_point").fetchall()
    statuses = ['Новый', 'Обработан', 'В пути', 'Выдан', 'Отменён']

    if request.method == 'POST':
        article_list = request.form.get('article_list', '').strip()
        order_date = request.form.get('order_date', '').strip()
        delivery_date = request.form.get('delivery_date', '').strip()
        pickup_point_id = request.form.get('pickup_point_id', '')
        client_name = request.form.get('client_name', '').strip()
        order_code = request.form.get('order_code', '').strip()
        status = request.form.get('status', 'Новый')

        conn.execute("""
            UPDATE `order` SET
                article_list=?, order_date=?, delivery_date=?,
                pickup_point_id=?, client_name=?, order_code=?, status=?
            WHERE id=?
        """, (article_list, order_date, delivery_date,
              int(pickup_point_id) if pickup_point_id else None,
              client_name, order_code, status, order_id))
        conn.commit()
        conn.close()
        flash('Заказ обновлён', 'success')
        return redirect(url_for('orders'))

    conn.close()
    return render_template('order_form.html',
                           order=order,
                           pickup_points=pickup_points,
                           statuses=statuses,
                           title=f'Редактирование заказа #{order_id}')


@app.route('/orders/delete/<int:order_id>', methods=['POST'])
@login_required
def order_delete(order_id):
    if not current_user.can_manage_orders():
        flash('Доступ запрещён', 'danger')
        return redirect(url_for('orders'))

    conn = get_db()
    conn.execute("DELETE FROM `order` WHERE id = ?", (order_id,))
    conn.commit()
    conn.close()
    flash('Заказ удалён', 'success')
    return redirect(url_for('orders'))



def _validate_product_form(form):
    errors = []
    if not form.get('name', '').strip():
        errors.append('Наименование товара обязательно')
    try:
        price = float(form.get('price', ''))
        if price < 0:
            errors.append('Цена не может быть отрицательной')
    except (ValueError, TypeError):
        errors.append('Некорректное значение цены')
    try:
        qty = int(form.get('quantity', ''))
        if qty < 0:
            errors.append('Количество не может быть отрицательным')
    except (ValueError, TypeError):
        errors.append('Некорректное значение количества')
    return errors


def _get_or_create_ref(conn, table, name_val):
    if not name_val:
        return None
    row = conn.execute(f"SELECT id FROM {table} WHERE name = ?", (name_val,)).fetchone()
    if row:
        return row['id']
    conn.execute(f"INSERT INTO {table} (name) VALUES (?)", (name_val,))
    row = conn.execute(f"SELECT id FROM {table} WHERE name = ?", (name_val,)).fetchone()
    return row['id']


def _insert_product(conn, form, image_filename):
    category_id = _get_or_create_ref(conn, 'category', form.get('category_new') or None)
    if not category_id:
        category_id = form.get('category_id') or None

    supplier_id = form.get('supplier_id') or None
    manufacturer_id = _get_or_create_ref(conn, 'manufacturer', form.get('manufacturer', '').strip()) or None

    conn.execute("""
        INSERT INTO product
            (article, name, unit, price, supplier_id, manufacturer_id,
             category_id, discount, quantity, description, image)
        VALUES (?,?,?,?,?,?,?,?,?,?,?)
    """, (
        form.get('article', '').strip(),
        form.get('name', '').strip(),
        form.get('unit', 'шт.').strip(),
        float(form.get('price', 0)),
        supplier_id,
        manufacturer_id,
        category_id,
        float(form.get('discount', 0)),
        int(form.get('quantity', 0)),
        form.get('description', '').strip(),
        image_filename,
    ))


def _update_product(conn, product_id, form, image_filename):
    category_id = _get_or_create_ref(conn, 'category', form.get('category_new') or None)
    if not category_id:
        category_id = form.get('category_id') or None

    supplier_id = form.get('supplier_id') or None
    manufacturer_id = _get_or_create_ref(conn, 'manufacturer', form.get('manufacturer', '').strip()) or None

    conn.execute("""
        UPDATE product SET
            article=?, name=?, unit=?, price=?, supplier_id=?,
            manufacturer_id=?, category_id=?, discount=?, quantity=?,
            description=?, image=?
        WHERE id=?
    """, (
        form.get('article', '').strip(),
        form.get('name', '').strip(),
        form.get('unit', 'шт.').strip(),
        float(form.get('price', 0)),
        supplier_id,
        manufacturer_id,
        category_id,
        float(form.get('discount', 0)),
        int(form.get('quantity', 0)),
        form.get('description', '').strip(),
        image_filename,
        product_id,
    ))



@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)


@app.route('/static/images/<filename>')
def static_image(filename):
    return send_from_directory(
        os.path.join(os.path.dirname(__file__), 'static', 'images'),
        filename
    )



if __name__ == '__main__':
    init_db()
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    app.run(debug=True, port=5000)
