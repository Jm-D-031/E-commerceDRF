from urllib.parse import quote_plus

from django.core.management.base import BaseCommand

from products.models import Product

# (name, brand, category, gender, color, sizes, price, stock, rating, description)
SHOES = [
    ("Air Zoom Pegasus 41", "Nike", "running", "men", "Black", "7,8,9,10,11,12", "129.99", 45, "4.7", "Responsive cushioning for daily road running."),
    ("Air Force 1 '07", "Nike", "sneakers", "unisex", "White", "6,7,8,9,10,11", "115.00", 80, "4.8", "The classic basketball-turned-street icon."),
    ("Pegasus Trail 5", "Nike", "running", "women", "Teal", "5,6,7,8,9", "139.99", 22, "4.5", "Grippy trail runner for mixed terrain."),
    ("Dunk Low Retro", "Nike", "sneakers", "men", "Panda", "7,8,9,10,11,12", "119.00", 0, "4.6", "Court-style low top with a heritage look."),
    ("Ultraboost Light", "Adidas", "running", "men", "Core Black", "7,8,9,10,11,12", "189.99", 30, "4.6", "Lightweight Boost midsole for energy return."),
    ("Samba OG", "Adidas", "casual", "unisex", "White/Green", "5,6,7,8,9,10,11", "100.00", 60, "4.7", "Terrace classic with a suede T-toe."),
    ("Stan Smith", "Adidas", "sneakers", "unisex", "White/Navy", "6,7,8,9,10,11", "95.00", 75, "4.5", "Clean leather tennis shoe, minimalist."),
    ("Adizero Boston 12", "Adidas", "running", "women", "Pink", "5,6,7,8,9", "159.99", 18, "4.4", "Race-day feel for tempo runs and long distance."),
    ("574 Core", "New Balance", "casual", "unisex", "Grey", "6,7,8,9,10,11,12", "89.99", 55, "4.6", "Heritage suede and mesh everyday sneaker."),
    ("Fresh Foam X 1080v13", "New Balance", "running", "women", "Cloud Blue", "5,6,7,8,9,10", "164.99", 25, "4.8", "Plush max-cushion trainer for easy miles."),
    ("990v6 Made in USA", "New Balance", "sneakers", "men", "Grey", "8,9,10,11,12", "199.99", 12, "4.9", "Premium suede and mesh, built in the USA."),
    ("Classic Leather", "Reebok", "casual", "unisex", "White", "6,7,8,9,10,11", "80.00", 40, "4.3", "Soft garment leather upper, retro profile."),
    ("Nano X4", "Reebok", "running", "men", "Black/Red", "7,8,9,10,11,12", "134.99", 14, "4.2", "Versatile trainer for gym and cross-training."),
    ("Chuck Taylor All Star", "Converse", "sneakers", "unisex", "Black", "5,6,7,8,9,10,11,12", "65.00", 120, "4.5", "The original canvas high-top."),
    ("Chuck 70 Low", "Converse", "sneakers", "women", "Egret", "5,6,7,8,9,10", "90.00", 35, "4.6", "Heavier canvas and cushier footbed."),
    ("Old Skool", "Vans", "casual", "unisex", "Black/White", "5,6,7,8,9,10,11,12", "70.00", 95, "4.7", "Skate staple with the signature side stripe."),
    ("Authentic", "Vans", "casual", "women", "Checkerboard", "5,6,7,8,9", "55.00", 42, "4.4", "Simple low-profile canvas lace-up."),
    ("Gel-Kayano 31", "ASICS", "running", "men", "Midnight", "8,9,10,11,12", "169.99", 20, "4.7", "Stability runner with soft, steady support."),
    ("Novablast 4", "ASICS", "running", "women", "Lilac", "5,6,7,8,9,10", "139.99", 28, "4.6", "Bouncy, energetic daily trainer."),
    ("1460 Smooth Leather Boot", "Dr. Martens", "boots", "unisex", "Black", "5,6,7,8,9,10,11", "169.00", 33, "4.7", "Iconic 8-eye boot with air-cushioned sole."),
    ("6-Inch Premium Waterproof", "Timberland", "boots", "men", "Wheat", "8,9,10,11,12,13", "198.00", 26, "4.8", "Waterproof nubuck work-to-weekend boot."),
    ("Original Cork Footbed Sandal", "Birkenstock", "sandals", "unisex", "Taupe", "5,6,7,8,9,10,11", "110.00", 50, "4.6", "Contoured cork footbed that molds to you."),
    ("Chaco Z/1 Classic", "Chaco", "sandals", "women", "Teal Wave", "5,6,7,8,9", "105.00", 0, "4.5", "Adjustable-strap adventure sandal."),
    ("Oxford Cap-Toe", "Clarks", "formal", "men", "Brown", "7,8,9,10,11,12", "149.99", 16, "4.3", "Polished leather dress shoe for the office."),
    ("Bailey Chelsea Boot", "Clarks", "boots", "women", "Tan", "5,6,7,8,9", "139.99", 21, "4.5", "Pull-on leather boot with elastic side panels."),
]


class Command(BaseCommand):
    help = "Seed the database with sample shoe products (idempotent)."

    def handle(self, *args, **options):
        created = 0
        for name, brand, cat, gender, color, sizes, price, stock, rating, desc in SHOES:
            _, was_created = Product.objects.update_or_create(
                name=name,
                brand=brand,
                defaults={
                    "category": cat,
                    "gender": gender,
                    "color": color,
                    "sizes": sizes,
                    "price": price,
                    "stock": stock,
                    "rating": rating,
                    "description": desc,
                    "image_url": f"https://placehold.co/600x400?text={quote_plus(brand + ' ' + name)}",
                },
            )
            created += was_created
        if options.get("verbosity", 1) > 0:
            self.stdout.write(self.style.SUCCESS(
                f"Seeded {len(SHOES)} products ({created} new). Total in DB: {Product.objects.count()}"
            ))
