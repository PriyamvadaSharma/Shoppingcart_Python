from flask import Flask, render_template, request, jsonify, session
import json
import os
from functools import wraps

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Change this to a secure random key

# Load automobile parts data
def load_parts_data():
    """Load automobile parts from JSON file"""
    try:
        with open('automobileParts.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

# Initialize cart in session if not exists
def init_cart():
    """Initialize shopping cart in session"""
    if 'cart' not in session:
        session['cart'] = []

# REST API Endpoints
@app.route('/api/parts', methods=['GET'])
def get_parts():
    """Get automobile parts list with pagination"""
    parts = load_parts_data()
    
    # Get pagination parameters
    page = request.args.get('page', 1, type=int)
    limit = request.args.get('limit', 10, type=int)
    
    # Calculate offset
    offset = (page - 1) * limit
    
    # Apply pagination
    paginated_parts = parts[offset:offset + limit]
    
    return jsonify({
        'parts': paginated_parts,
        'total': len(parts),
        'page': page,
        'limit': limit,
        'total_pages': (len(parts) + limit - 1) // limit
    })

@app.route('/api/parts/<int:part_id>', methods=['GET'])
def get_part_by_id(part_id):
    """Get automobile part details by id"""
    parts = load_parts_data()
    
    for part in parts:
        if part['id'] == part_id:
            return jsonify(part)
    
    return jsonify({'error': 'Part not found'}), 404

@app.route('/api/parts/search', methods=['GET'])
def search_parts():
    """Search automobile parts by name, description, manufacturer, or price"""
    parts = load_parts_data()
    
    # Get search parameters
    query = request.args.get('q', '').lower()
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)
    manufacturer = request.args.get('manufacturer', '').lower()
    
    # Filter parts based on search criteria
    filtered_parts = []
    
    for part in parts:
        # Text search in name, description, and manufacturer
        if query:
            if (query in part['name'].lower() or 
                query in part['description'].lower() or 
                query in part['manufacturer'].lower()):
                matches_query = True
            else:
                matches_query = False
        else:
            matches_query = True
        
        # Price range filter
        matches_price = True
        if min_price is not None and part['price'] < min_price:
            matches_price = False
        if max_price is not None and part['price'] > max_price:
            matches_price = False
        
        # Manufacturer filter
        matches_manufacturer = True
        if manufacturer and manufacturer not in part['manufacturer'].lower():
            matches_manufacturer = False
        
        # Add to results if all criteria match
        if matches_query and matches_price and matches_manufacturer:
            filtered_parts.append(part)
    
    # Apply pagination to search results
    page = request.args.get('page', 1, type=int)
    limit = request.args.get('limit', 10, type=int)
    offset = (page - 1) * limit
    
    paginated_parts = filtered_parts[offset:offset + limit]
    
    return jsonify({
        'parts': paginated_parts,
        'total': len(filtered_parts),
        'page': page,
        'limit': limit,
        'total_pages': (len(filtered_parts) + limit - 1) // limit
    })

# Shopping Cart API Endpoints
@app.route('/api/cart', methods=['GET'])
def get_cart():
    """Get current shopping cart"""
    init_cart()
    cart_items = []
    total_price = 0
    
    parts = load_parts_data()
    parts_dict = {part['id']: part for part in parts}
    
    for item in session['cart']:
        part_id = item['part_id']
        quantity = item['quantity']
        
        if part_id in parts_dict:
            part = parts_dict[part_id].copy()
            part['quantity'] = quantity
            part['subtotal'] = part['price'] * quantity
            cart_items.append(part)
            total_price += part['subtotal']
    
    return jsonify({
        'items': cart_items,
        'total_price': round(total_price, 2),
        'total_items': len(cart_items)
    })

@app.route('/api/cart/add', methods=['POST'])
def add_to_cart():
    """Add a product to the shopping cart"""
    init_cart()
    
    data = request.get_json()
    part_id = data.get('part_id')
    quantity = data.get('quantity', 1)
    
    if not part_id:
        return jsonify({'error': 'Part ID is required'}), 400
    
    # Check if part exists
    parts = load_parts_data()
    part_exists = any(part['id'] == part_id for part in parts)
    
    if not part_exists:
        return jsonify({'error': 'Part not found'}), 404
    
    # Check if item already in cart
    item_found = False
    for item in session['cart']:
        if item['part_id'] == part_id:
            item['quantity'] += quantity
            item_found = True
            break
    
    # If not found, add new item
    if not item_found:
        session['cart'].append({
            'part_id': part_id,
            'quantity': quantity
        })
    
    session.modified = True
    return jsonify({'message': 'Item added to cart successfully'})

@app.route('/api/cart/remove', methods=['POST'])
def remove_from_cart():
    """Remove a product from the shopping cart"""
    init_cart()
    
    data = request.get_json()
    part_id = data.get('part_id')
    
    if not part_id:
        return jsonify({'error': 'Part ID is required'}), 400
    
    # Remove item from cart
    session['cart'] = [item for item in session['cart'] if item['part_id'] != part_id]
    session.modified = True
    
    return jsonify({'message': 'Item removed from cart successfully'})

@app.route('/api/cart/update', methods=['POST'])
def update_cart_quantity():
    """Update quantity of a product in the shopping cart"""
    init_cart()
    
    data = request.get_json()
    part_id = data.get('part_id')
    quantity = data.get('quantity', 1)
    
    if not part_id:
        return jsonify({'error': 'Part ID is required'}), 400
    
    if quantity <= 0:
        # Remove item if quantity is 0 or negative
        session['cart'] = [item for item in session['cart'] if item['part_id'] != part_id]
    else:
        # Update quantity
        item_found = False
        for item in session['cart']:
            if item['part_id'] == part_id:
                item['quantity'] = quantity
                item_found = True
                break
        
        if not item_found:
            return jsonify({'error': 'Item not found in cart'}), 404
    
    session.modified = True
    return jsonify({'message': 'Cart updated successfully'})

@app.route('/api/cart/clear', methods=['POST'])
def clear_cart():
    """Clear all items from the shopping cart"""
    session['cart'] = []
    session.modified = True
    return jsonify({'message': 'Cart cleared successfully'})

# Web Interface Routes
@app.route('/')
def index():
    """Main page with product list"""
    return render_template('index.html')

@app.route('/product/<int:part_id>')
def product_detail(part_id):
    """Product detail page"""
    return render_template('product_detail.html', part_id=part_id)

@app.route('/cart')
def cart_page():
    """Shopping cart page"""
    return render_template('cart.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)