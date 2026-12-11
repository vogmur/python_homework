from address import Address
from mailing import Mailing

# Создаем адрес получателя
to_addr = Address("123456", "Москва", "Тверская", "10", "25")

# Создаем адрес отправителя
from_addr = Address("654321", "Санкт-Петербург", "Невский", "5", "12")

# Создаем почтовое отправление, вкладывая в него адреса
mail = Mailing(to_addr, from_addr, 350, "TRACK123456")

# Печатаем результат
print(f"Отправление {mail.track} из {mail.from_address.index}, "
      f"{mail.from_address.city}, {mail.from_address.street}, "
      f"{mail.from_address.house} - {mail.from_address.apartment} в "
      f"{mail.to_address.index}, {mail.to_address.city}, "
      f"{mail.to_address.street}, {mail.to_address.house} - "
      f"{mail.to_address.apartment}. Стоимость {mail.cost} рублей.")
