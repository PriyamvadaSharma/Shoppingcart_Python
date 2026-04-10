# Automobile Parts Shopping Cart

A comprehensive e-commerce web application for automobile parts built with Python Flask. This application provides a complete shopping experience with product browsing, search functionality, and cart management.

## Features

### REST API Endpoints
- **GET /api/parts**: Get automobile parts list with pagination
- **GET /api/parts/{id}**: Get automobile part details by ID
- **GET /api/parts/search**: Search automobile parts by name, description, manufacturer, or price
- **GET /api/cart**: Get current shopping cart
- **POST /api/cart/add**: Add a product to the shopping cart
- **POST /api/cart/remove**: Remove a product from the shopping cart
- **POST /api/cart/update**: Update quantity of a product in the cart
- **POST /api/cart/clear**: Clear all items from the shopping cart

### Web Interface Features
- **Product Listing**: Browse all automobile parts with pagination
- **Search Bar**: Search products by name, description, or manufacturer
- **Advanced Filtering**: Filter products by manufacturer and price range
- **Product Details**: View detailed information about each product
- **Shopping Cart**: Add/remove items, update quantities, view total price
- **Responsive Design**: Works on desktop, tablet, and mobile devices

## Project Structure

```
Shopping Cart/
├── app.py                      # Main Flask application
├── automobileParts.json        # Product data
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── templates/                  # HTML templates
│   ├── base.html              # Base template
│   ├── index.html             # Home page
│   ├── product_detail.html    # Product detail page
│   └── cart.html              # Shopping cart page
└── static/                     # Static files
    ├── css/
    │   └── style.css          # Custom styles
    └── js/
        └── main.js            # JavaScript functionality
```

## Installation & Setup

1. **Clone or download the project** to your local machine

2. **Navigate to the project directory**:
   ```bash
   cd "Shopping Cart"
   ```

3. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   ```

4. **Activate the virtual environment**:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

5. **Install the required packages**:
   ```bash
   pip install -r requirements.txt
   ```

6. **Run the application**:
   ```bash
   python app.py
   ```

7. **Open your web browser** and navigate to:
   ```
   http://localhost:5000
   ```

## Usage

### Web Interface

1. **Browse Products**: Visit the home page to see all available automobile parts
2. **Search**: Use the search bar to find specific products
3. **Filter**: Use the manufacturer dropdown and price sliders to filter products
4. **View Details**: Click "View Details" on any product to see more information
5. **Add to Cart**: Click "Add to Cart" to add items to your shopping cart
6. **Manage Cart**: Visit the cart page to update quantities or remove items

### API Usage

The application provides REST API endpoints that can be used with tools like curl, Postman, or integrated into other applications.

#### Examples:

**Get all parts with pagination:**
```bash
curl "http://localhost:5000/api/parts?page=1&limit=10"
```

**Search for brake parts:**
```bash
curl "http://localhost:5000/api/parts/search?q=brake"
```

**Get part details:**
```bash
curl "http://localhost:5000/api/parts/1"
```

**Add item to cart:**
```bash
curl -X POST "http://localhost:5000/api/cart/add" \
     -H "Content-Type: application/json" \
     -d '{"part_id": 1, "quantity": 2}'
```

## Data Structure

The application uses a JSON file (`automobileParts.json`) containing automobile parts data with the following structure:

```json
{
  "id": 1,
  "name": "Brake Pad Set",
  "description": "High quality brake pad set.",
  "image_url": "https://example.com/images/brake_pad_set.png",
  "price": 45.99,
  "manufacturer": "Brembo",
  "model_compatibility": ["Model A", "Model B", "Model C"],
  "part_number": "BP123",
  "stock": 20,
  "specifications": {
    "weight": "1.2kg",
    "dimensions": "15x10x2cm",
    "material": "Ceramic"
  }
}
```

## Technical Features

- **Session-based Cart**: Shopping cart data is stored in Flask sessions
- **Responsive Design**: Bootstrap 5 for mobile-friendly interface
- **AJAX Integration**: Dynamic content loading without page refreshes
- **Error Handling**: Comprehensive error handling for API endpoints
- **Search & Filtering**: Advanced search with multiple criteria
- **Pagination**: Efficient handling of large product catalogs

## Configuration

You can customize the application by modifying the following in `app.py`:

- **Secret Key**: Change `app.secret_key` for production
- **Port**: Modify the port in `app.run(port=5000)`
- **Debug Mode**: Set `debug=False` for production

## Browser Support

- Chrome (recommended)
- Firefox
- Safari
- Edge
- Mobile browsers

## Troubleshooting

### Common Issues:

1. **Port already in use**: Change the port in `app.py` or kill the process using port 5000
2. **Module not found**: Make sure you've activated the virtual environment and installed requirements
3. **Images not loading**: The sample data uses placeholder image URLs
4. **Cart not persisting**: Make sure cookies are enabled in your browser

## Future Enhancements

- User authentication and accounts
- Payment integration
- Order history
- Inventory management
- Product reviews and ratings
- Email notifications
- Admin dashboard

## License

This project is open source and available under the MIT License.