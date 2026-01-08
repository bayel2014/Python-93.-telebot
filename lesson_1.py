# class Group:
#     def __init__(self , name , count ):
#         self.name = name
#         self.count = count

#     def main(self):
#         print(f'Новая группа {self.name}, количество студентов {self.count}')

# a = Group('Group 93', 6)
# print(a.main())

class Phone:
    def __init__(self, brand, model,):
        self.brand = brand
        self.model = model

    def main(self):
        print(f'smartphone {self.brand} iphone{self.model}')

    def iphone(self):
        print(f'отключен {self.brand} модель {self.model}')
    
class Samsung(Phone):
    def charge(self):
        print(f" {self.brand} samsung {self.model}")

phone = Phone("iphone", "17 pro max",)
phone.main()
phone.iphone()

Samsung_Phone = Samsung("Samsung", "S25 ULTRA")
Samsung_Phone.charge()
    

