from smartphone import Smartphone

catalog = [
    Smartphone("Apple", "iPhone 15", "+79111111111"),
    Smartphone("Samsung", "Galaxy S24", "+79111111112"),
    Smartphone("Xiaomi", "14 Pro", "+79111111113"),
    Smartphone("Google", "Pixel 8", "+79111111114"),
    Smartphone("Huawei", "P60", "+79111111115"),
]

for phone in catalog:
    print(f"{phone.brand} - {phone.model}. {phone.phone_number}")
