
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py makemigrations products
python manage.py migrate
python manage.py seed_products    # loads 24 shoes
python manage.py test             # optional: run the tests
python manage.py runserver
```

