from flask import Flask, render_template, request, redirect, url_for, flash
import pandas as pd
from datetime import datetime, timezone
import os

app = Flask(__name__)
app.secret_key = "billing_secret_key"

# CSV file to store data
DATA_FILE = "products.csv"

# Load or create the product list
try:
    if os.path.exists(DATA_FILE):
        products = pd.read_csv(DATA_FILE)
    else:
        products = pd.DataFrame(columns=["Product_ID", "Product_Name", "Price", "GST"])
except (pd.errors.EmptyDataError, pd.errors.ParserError):
    products = pd.DataFrame(columns=["Product_ID", "Product_Name", "Price", "GST"])

# ---------- ROUTES ----------

@app.route('/')
def home():
    global products
    if os.path.exists(DATA_FILE):
        try:
            products = pd.read_csv(DATA_FILE)
        except (pd.errors.EmptyDataError, pd.errors.ParserError):
            products = pd.DataFrame(columns=["Product_ID", "Product_Name", "Price", "GST"])
    try:
        return render_template('home.html', products=products.to_dict('records'))
    except Exception as e:
        return f"<h1>Error loading page: {e}</h1>", 500

@app.route('/add_product', methods=['POST'])
def add_product():
    try:
        product_id = request.form['product_id'].strip()
        product_name = request.form['product_name'].strip()
        price_str = request.form['price'].strip()
        gst_str = request.form['gst'].strip()
        
        if not product_id or not product_name or not price_str or not gst_str:
            raise ValueError("All fields are required")
        
        price = float(price_str)
        gst = float(gst_str)
        
        if price < 0 or gst < 0:
            raise ValueError("Price and GST must be positive numbers")

        global products
        new_product = pd.DataFrame([[product_id, product_name, price, gst]],
                                   columns=["Product_ID", "Product_Name", "Price", "GST"])
        products = pd.concat([products, new_product], ignore_index=True)
        products.to_csv(DATA_FILE, index=False)

        flash("Product added successfully!", "success")
    except (ValueError, KeyError):
        flash("Invalid input! Please check all fields.", "danger")
    return redirect(url_for('home'))

@app.route('/generate_bill', methods=['POST'])
def generate_bill():
    global products
    if os.path.exists(DATA_FILE):
        try:
            products = pd.read_csv(DATA_FILE)
        except (pd.errors.EmptyDataError, pd.errors.ParserError):
            products = pd.DataFrame(columns=["Product_ID", "Product_Name", "Price", "GST"])
    
    selected_items = request.form.getlist('product')
    selected_products = products[products['Product_ID'].isin(selected_items)]

    if selected_products.empty:
        flash("Please select at least one product to generate a bill!", "warning")
        return redirect(url_for('home'))

    subtotal = selected_products['Price'].sum()
    total_gst = (selected_products['GST'] * selected_products['Price'] / 100).sum()
    total = subtotal + total_gst

    date = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")

    try:
        return render_template('note.html', 
                               items=selected_products.to_dict('records'),
                               subtotal=subtotal, total_gst=total_gst, total=total, date=date)
    except Exception as e:
        flash(f"Error generating bill: {e}", "danger")
        return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
