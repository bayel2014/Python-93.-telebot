# class Car:
#     def __init__(self, model, brand, year, color, motor):
#         self.brand = brand
#         self.model = model
#         self.year  = year
#         self.color = color
#         self.motor = motor

#     def info(self):
#         print(f'brand {self.brand} model {self.model}'
#               f'год выпуска {self.year} цвет машины {self.color} двигатель {self.motor}')
        
# mercedes = Car ( brand= 'Mercedes', model= 'cls63E', year= '2023', color= 'black', motor= 'V16')
# bmw = Car (brand='bmw', model='M5 F90', year='2022', color='blue', motor='V16')

# bmw.info()
# mercedes.info()
# info()

class User:
    def __init__(self, name, age, balance):
        self.name = name
        self.__age = age
        self.__balance = balance


    def set_age(self, new_age):
        if new_age < 0:
            print('Возраст не может быть отрицательным')
        else:
            self.__age = new_age

    def get_info(self):
        print(f'Имя: {self.name}, Возраст: {self.__age}, Баланс: {self.__balance}')

user = User('Baiel', 11, 120)

print('Старые данные')
print(user.get_info())

new_age = -5

user.set_age(new_age)
print('Новые Данные')
print(user.get_info())