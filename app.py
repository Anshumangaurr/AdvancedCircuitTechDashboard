from flask import Flask, render_template, request, redirect, url_for, g
import mysql.connector

app = Flask(__name__)

# ------------------ DB CONNECTION ------------------
def get_db():
    if 'db' not in g:
        g.db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Lpgroup@love22",
            database="AdvancedCircuitTechnologies"
        )
    return g.db

def get_cursor():
    return get_db().cursor(dictionary=True)

@app.teardown_appcontext
def close_db(error):
    if 'db' in g:
        g.db.close()

# ------------------ HOME ROUTE ------------------
@app.route('/')
def index():
    return render_template('index.html')

# ------------------ EMPLOYEES ------------------
# ------------------ EMPLOYEES CRUD ------------------

@app.route('/employees', methods=['GET', 'POST'])
@app.route('/employees/', methods=['GET', 'POST'])
def employees():
    db = get_db()
    cursor = get_cursor()

    if request.method == 'POST':
        name = request.form['name']
        contact_number = request.form['contact_number']
        position = request.form['position']
        address = request.form['address']
        salary = request.form['salary']

        cursor.execute(
            "INSERT INTO Employees (name, contact_number, position, address, salary) VALUES (%s, %s, %s, %s, %s)",
            (name, contact_number, position, address, salary)
        )
        db.commit()
        return redirect(url_for('employees'))

    cursor.execute("SELECT * FROM Employees")
    employees = cursor.fetchall()
    return render_template('employees.html', employees=employees)


@app.route('/employees/edit/<int:emp_id>', methods=['GET', 'POST'])
def edit_employee(emp_id):
    db = get_db()
    cursor = get_cursor()

    if request.method == 'POST':
        name = request.form['name']
        contact_number = request.form['contact_number']
        position = request.form['position']
        address = request.form['address']
        salary = request.form['salary']

        cursor.execute(
            "UPDATE Employees SET name=%s, contact_number=%s, position=%s, address=%s, salary=%s WHERE emp_id=%s",
            (name, contact_number, position, address, salary, emp_id)
        )
        db.commit()
        return redirect(url_for('employees'))

    cursor.execute("SELECT * FROM Employees WHERE emp_id = %s", (emp_id,))
    employee = cursor.fetchone()
    return render_template('edit_employee.html', employee=employee)


@app.route('/employees/delete/<int:emp_id>', methods=['GET'])
def delete_employee(emp_id):
    db = get_db()
    cursor = get_cursor()
    cursor.execute("DELETE FROM Employees WHERE emp_id = %s", (emp_id,))
    db.commit()
    return redirect(url_for('employees'))
# ------------------ PRODUCTS ------------------
# -------------------- PRODUCTS CRUD --------------------
@app.route('/products', methods=['GET', 'POST'])
def products():
    db = get_db()
    cursor = db.cursor(dictionary=True)

    if request.method == 'POST':
        name = request.form['name']
        type_ = request.form['type']
        price = request.form['price']
        description = request.form['description']
        active_quantity = request.form['active_quantity']
        used_quantity = request.form['used_quantity']

        cursor.execute("""
            INSERT INTO Products (name, type, price, description, active_quantity, used_quantity)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (name, type_, price, description, active_quantity, used_quantity))
        db.commit()
        cursor.close()
        return redirect(url_for('products'))

    cursor.execute("SELECT * FROM Products")
    products = cursor.fetchall()
    cursor.close()
    return render_template('products.html', products=products)


@app.route('/products/edit/<int:product_id>', methods=['GET', 'POST'])
def edit_product(product_id):
    db = get_db()
    cursor = db.cursor(dictionary=True)

    if request.method == 'POST':
        name = request.form['name']
        type_ = request.form['type']
        price = request.form['price']
        description = request.form['description']
        active_quantity = request.form['active_quantity']
        used_quantity = request.form['used_quantity']

        cursor.execute("""
            UPDATE Products
            SET name=%s, type=%s, price=%s, description=%s,
                active_quantity=%s, used_quantity=%s
            WHERE product_id=%s
        """, (name, type_, price, description, active_quantity, used_quantity, product_id))
        db.commit()
        cursor.close()
        return redirect(url_for('products'))

    cursor.execute("SELECT * FROM Products WHERE product_id = %s", (product_id,))
    product = cursor.fetchone()
    cursor.close()
    return render_template('edit_product.html', product=product)


@app.route('/products/delete/<int:product_id>', methods=['GET'])
def delete_product(product_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM Products WHERE product_id = %s", (product_id,))
    db.commit()
    cursor.close()
    return redirect(url_for('products'))

@app.route('/lights', methods=['GET', 'POST'])
def list_lights():
    db = get_db()
    cursor = db.cursor(dictionary=True)

    if request.method == 'POST':
        type_ = request.form['type']
        wattage = request.form['wattage']
        brand = request.form['brand']

        cursor.execute(
            "INSERT INTO Lights (type, wattage, brand) VALUES (%s, %s, %s)",
            (type_, wattage, brand)
        )
        db.commit()
        return redirect(url_for('list_lights'))

    cursor.execute("SELECT * FROM Lights")
    lights = cursor.fetchall()
    cursor.close()
    return render_template('lights.html', lights=lights)


@app.route('/lights/edit/<int:light_id>', methods=['GET', 'POST'])
def edit_light(light_id):
    db = get_db()
    cursor = db.cursor(dictionary=True)

    if request.method == 'POST':
        type_ = request.form['type']
        wattage = request.form['wattage']
        brand = request.form['brand']

        cursor.execute(
            "UPDATE Lights SET type=%s, wattage=%s, brand=%s WHERE light_id=%s",
            (type_, wattage, brand, light_id)
        )
        db.commit()
        cursor.close()
        return redirect(url_for('list_lights'))

    cursor.execute("SELECT * FROM Lights WHERE light_id = %s", (light_id,))
    light = cursor.fetchone()
    cursor.close()
    return render_template('edit_light.html', light=light)


@app.route('/lights/delete/<int:light_id>')
def delete_light(light_id):
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("DELETE FROM Lights WHERE light_id = %s", (light_id,))
    db.commit()
    cursor.close()
    return redirect(url_for('list_lights'))

# ------------------ INVENTORY LIGHT ------------------

# ------------------ List Inventory Light ------------------
@app.route('/inventory_light')
def inventory_light():
    msg = request.args.get('msg')
    cur = mysql.connection.cursor(dictionary=True)
    cur.execute("SELECT * FROM Inventory_Light")
    data = cur.fetchall()
    cur.close()
    return render_template('inventory_light.html', inventory_light=data, message=msg)

# ------------------ Add Inventory Light ------------------
@app.route('/add_inventory_light', methods=['POST'])
def add_inventory_light():
    material_name = request.form['material_name']
    quantity = request.form['quantity']
    description = request.form['description']
    active_quantity = request.form['active_quantity']

    cur = mysql.connection.cursor()
    cur.execute("""
        INSERT INTO Inventory_Light (material_name, quantity, description, active_quantity)
        VALUES (%s, %s, %s, %s)
    """, (material_name, quantity, description, active_quantity))
    mysql.connection.commit()
    cur.close()
    return redirect(url_for('inventory_light', msg="Inventory Light item added successfully"))

# ------------------ Edit Inventory Light ------------------
@app.route('/inventory_light/edit/<int:material_id>', methods=['GET'])
def edit_inventory_light(material_id):
    cur = mysql.connection.cursor(dictionary=True)
    cur.execute("SELECT * FROM Inventory_Light WHERE material_id=%s", (material_id,))
    item = cur.fetchone()
    cur.close()
    return render_template('edit_inventory_light.html', item=item)

# ------------------ Update Inventory Light ------------------
@app.route('/update_inventory_light', methods=['POST'])
def update_inventory_light():
    material_id = request.form['material_id']
    material_name = request.form['material_name']
    quantity = request.form['quantity']
    description = request.form['description']
    active_quantity = request.form['active_quantity']

    cur = mysql.connection.cursor()
    cur.execute("""
        UPDATE Inventory_Light
        SET material_name=%s, quantity=%s, description=%s, active_quantity=%s
        WHERE material_id=%s
    """, (material_name, quantity, description, active_quantity, material_id))
    mysql.connection.commit()
    cur.close()
    return redirect(url_for('inventory_light', msg="Inventory Light item updated successfully"))

# ------------------ Delete Inventory Light ------------------
@app.route('/delete_inventory_light/<int:material_id>', methods=['GET'])
def delete_inventory_light(material_id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM Inventory_Light WHERE material_id=%s", (material_id,))
    mysql.connection.commit()
    cur.close()
    return redirect(url_for('inventory_light', msg="Inventory Light item deleted successfully"))

if __name__ == '__main__':
    app.run(debug=True)
# ------------------ CLIENTS ------------------
@app.route('/products')
def products():
    cur = mysql.connection.cursor(dictionary=True)
    cur.execute("SELECT * FROM Products")
    data = cur.fetchall()
    cur.close()
    return render_template('products.html', products=data)

# ------------------ Add Product ------------------
@app.route('/products/add', methods=['POST'])
def add_product():
    name = request.form['name']
    type_ = request.form['type']
    price = request.form['price']
    description = request.form['description']
    active_quantity = request.form['active_quantity']
    used_quantity = request.form['used_quantity']

    cur = mysql.connection.cursor()
    cur.execute("""
        INSERT INTO Products (name, type, price, description, active_quantity, used_quantity)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (name, type_, price, description, active_quantity, used_quantity))
    mysql.connection.commit()
    cur.close()
    return redirect(url_for('products'))

# ------------------ Edit Product Form ------------------
@app.route('/products/edit/<int:product_id>')
def edit_product(product_id):
    cur = mysql.connection.cursor(dictionary=True)
    cur.execute("SELECT * FROM Products WHERE product_id=%s", (product_id,))
    product = cur.fetchone()
    cur.close()
    return render_template('edit_product.html', product=product)

# ------------------ Update Product ------------------
@app.route('/products/update', methods=['POST'])
def update_product():
    product_id = request.form['product_id']
    name = request.form['name']
    type_ = request.form['type']
    price = request.form['price']
    description = request.form['description']
    active_quantity = request.form['active_quantity']
    used_quantity = request.form['used_quantity']

    cur = mysql.connection.cursor()
    cur.execute("""
        UPDATE Products
        SET name=%s, type=%s, price=%s, description=%s, active_quantity=%s, used_quantity=%s
        WHERE product_id=%s
    """, (name, type_, price, description, active_quantity, used_quantity, product_id))
    mysql.connection.commit()
    cur.close()
    return redirect(url_for('products'))

# ------------------ Delete Product ------------------
@app.route('/products/delete/<int:product_id>')
def delete_product(product_id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM Products WHERE product_id=%s", (product_id,))
    mysql.connection.commit()
    cur.close()
    return redirect(url_for('products'))

if __name__ == '__main__':
    app.run(debug=True)

# ------------------ ORDERS ------------------
@app.route('/orders')
def list_orders():
    cursor = get_cursor()
    cursor.execute("SELECT * FROM Orders")
    orders = cursor.fetchall()
    return render_template('orders.html', orders=orders)

@app.route('/orders/add', methods=['POST'])
def add_order():
    cursor = get_cursor()
    cursor.execute("""
        INSERT INTO Orders (product_id, client_id, quantity, status) 
        VALUES (%s, %s, %s, %s)
    """, (
        request.form['product_id'],
        request.form['client_id'],
        request.form['quantity'],
        request.form['status']
    ))
    get_db().commit()
    return redirect(url_for('list_orders'))

@app.route('/orders/edit/<int:order_id>', methods=['POST'])
def edit_order(order_id):
    cursor = get_cursor()
    cursor.execute("""
        UPDATE Orders 
        SET product_id=%s, client_id=%s, quantity=%s, status=%s 
        WHERE order_id=%s
    """, (
        request.form['product_id'],
        request.form['client_id'],
        request.form['quantity'],
        request.form['status'],
        order_id
    ))
    get_db().commit()
    return redirect(url_for('list_orders'))

@app.route('/orders/delete/<int:order_id>')
def delete_order(order_id):
    cursor = get_cursor()
    cursor.execute("DELETE FROM Orders WHERE order_id = %s", (order_id,))
    get_db().commit()
    return redirect(url_for('list_orders'))

# ------------------ BATTERIES ------------------
@app.route('/batteries')
def list_batteries():
    cursor = get_cursor()
    cursor.execute("SELECT * FROM Batteries")
    batteries = cursor.fetchall()
    return render_template('batteries.html', batteries=batteries)

@app.route('/batteries/add', methods=['POST'])
def add_battery():
    cursor = get_cursor()
    cursor.execute("""
        INSERT INTO Batteries (name, capacity, brand) 
        VALUES (%s, %s, %s)
    """, (
        request.form['name'],
        request.form['capacity'],
        request.form['brand']
    ))
    get_db().commit()
    return redirect(url_for('list_batteries'))

@app.route('/batteries/edit/<int:battery_id>', methods=['POST'])
def edit_battery(battery_id):
    cursor = get_cursor()
    cursor.execute("""
        UPDATE Batteries 
        SET name=%s, capacity=%s, brand=%s 
        WHERE battery_id=%s
    """, (
        request.form['name'],
        request.form['capacity'],
        request.form['brand'],
        battery_id
    ))
    get_db().commit()
    return redirect(url_for('list_batteries'))

@app.route('/batteries/delete/<int:battery_id>')
def delete_battery(battery_id):
    cursor = get_cursor()
    cursor.execute("DELETE FROM Batteries WHERE battery_id = %s", (battery_id,))
    get_db().commit()
    return redirect(url_for('list_batteries'))

# ------------------ INVENTORY ------------------
@app.route('/inventory')
def list_inventory():
    cursor = get_cursor()
    cursor.execute("SELECT * FROM Inventory")
    inventory = cursor.fetchall()
    return render_template('inventory.html', inventory=inventory)

@app.route('/inventory/add', methods=['POST'])
def add_inventory():
    cursor = get_cursor()
    cursor.execute("""
        INSERT INTO Inventory (product_id, emp_id, quantity, active_quantity) 
        VALUES (%s, %s, %s, %s)
    """, (
        request.form['product_id'],
        request.form['emp_id'],
        request.form['quantity'],
        request.form['active_quantity']
    ))
    get_db().commit()
    return redirect(url_for('list_inventory'))

@app.route('/inventory/edit/<int:inv_id>', methods=['POST'])
def edit_inventory(inv_id):
    cursor = get_cursor()
    cursor.execute("""
        UPDATE Inventory 
        SET product_id=%s, emp_id=%s, quantity=%s, active_quantity=%s 
        WHERE inv_id=%s
    """, (
        request.form['product_id'],
        request.form['emp_id'],
        request.form['quantity'],
        request.form['active_quantity'],
        inv_id
    ))
    get_db().commit()
    return redirect(url_for('list_inventory'))

@app.route('/inventory/delete/<int:inv_id>')
def delete_inventory(inv_id):
    cursor = get_cursor()
    cursor.execute("DELETE FROM Inventory WHERE inv_id = %s", (inv_id,))
    get_db().commit()
    return redirect(url_for('list_inventory'))

# ------------------ SOURCING ------------------
@app.route('/sourcing')
def list_sourcing():
    cursor = get_cursor()
    cursor.execute("SELECT * FROM Sourcing")
    sourcing = cursor.fetchall()
    return render_template('sourcing.html', sourcing=sourcing)

@app.route('/sourcing/add', methods=['POST'])
def add_sourcing():
    cursor = get_cursor()
    cursor.execute("""
        INSERT INTO Sourcing (product_id, supplier, cost) 
        VALUES (%s, %s, %s)
    """, (
        request.form['product_id'],
        request.form['supplier'],
        request.form['cost']
    ))
    get_db().commit()
    return redirect(url_for('list_sourcing'))

@app.route('/sourcing/edit/<int:source_id>', methods=['POST'])
def edit_sourcing(source_id):
    cursor = get_cursor()
    cursor.execute("""
        UPDATE Sourcing 
        SET product_id=%s, supplier=%s, cost=%s 
        WHERE source_id=%s
    """, (
        request.form['product_id'],
        request.form['supplier'],
        request.form['cost'],
        source_id
    ))
    get_db().commit()
    return redirect(url_for('list_sourcing'))

@app.route('/sourcing/delete/<int:source_id>')
def delete_sourcing(source_id):
    cursor = get_cursor()
    cursor.execute("DELETE FROM Sourcing WHERE source_id = %s", (source_id,))
    get_db().commit()
    return redirect(url_for('list_sourcing'))

# ------------------ CABINETS ------------------
@app.route('/cabinets')
def list_cabinets():
    cursor = get_cursor()
    cursor.execute("SELECT * FROM Cabinets")
    cabinets = cursor.fetchall()
    return render_template('cabinets.html', cabinets=cabinets)

@app.route('/cabinets/add', methods=['POST'])
def add_cabinet():
    cursor = get_cursor()
    cursor.execute("""
        INSERT INTO Cabinets (name, size, material) 
        VALUES (%s, %s, %s)
    """, (
        request.form['name'],
        request.form['size'],
        request.form['material']
    ))
    get_db().commit()
    return redirect(url_for('list_cabinets'))

@app.route('/cabinets/edit/<int:cabinet_id>', methods=['POST'])
def edit_cabinet(cabinet_id):
    cursor = get_cursor()
    cursor.execute("""
        UPDATE Cabinets 
        SET name=%s, size=%s, material=%s 
        WHERE cabinet_id=%s
    """, (
        request.form['name'],
        request.form['size'],
        request.form['material'],
        cabinet_id
    ))
    get_db().commit()
    return redirect(url_for('list_cabinets'))

@app.route('/cabinets/delete/<int:cabinet_id>')
def delete_cabinet(cabinet_id):
    cursor = get_cursor()
    cursor.execute("DELETE FROM Cabinets WHERE cabinet_id = %s", (cabinet_id,))
    get_db().commit()
    return redirect(url_for('list_cabinets'))

# ------------------ MAIN ------------------
if __name__ == '__main__':
    app.run(debug=True)
