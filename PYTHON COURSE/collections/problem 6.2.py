products = {
    "Laptop": 55000,
    "Headphones": 3000,
    "Keyboard": 1200,
    "Monitor": 15000,
    "Mouse": 800
}


highest= max(products, key=products.get)

print(products[highest])
