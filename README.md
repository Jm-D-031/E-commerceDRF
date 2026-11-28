# Shoe Store API (Django REST Framework)

## Run it
```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py makemigrations products
python manage.py migrate
python manage.py seed_products    # loads 24 shoes
python manage.py test             # optional: run the tests
python manage.py runserver
```
Open http://127.0.0.1:8000/ in your browser (redirects to the API root).

## Endpoints
| Method | URL | What it does |
|---|---|---|
| GET | /api/products/ | List shoes (paginated, 10 per page) |
| GET | /api/products/1/ | Single shoe |
| POST | /api/products/ | Create a shoe |
| PUT/PATCH | /api/products/1/ | Update a shoe |
| DELETE | /api/products/1/ | Delete a shoe |
| GET | /api/products/brands/ | Brands with product counts |
| GET | /api/products/top_rated/ | 5 best-rated shoes |

## Query examples
- /api/products/?brand=Nike
- /api/products/?category=running&gender=women
- /api/products/?min_price=50&max_price=120
- /api/products/?in_stock=true
- /api/products/?search=leather
- /api/products/?ordering=-rating   (or `price`, `-price`)
- /api/products/?page=2

Optional admin: `python manage.py createsuperuser` then visit /admin/.
