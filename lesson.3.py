class Character:
    def __init__(self, name, damage, hp):
        self.name =name
        self.damage = damage
        self.hp = hp

    def attack (self):
        print(f'{self.name} наносит {self.damage} урона ')

    def info(self):
        print(f'Имя: {self.name}')
        print(f'Здоровье: {self.hp}')
        print(f' урон: {self.damage}')

class Warrior(Character):
    def __init__(self, name, hp, damage, gun):
        super().__init__(name, hp, damage)
        
        self.gun = gun

    def attack(self):
        print(f'воин {self.name} атакует пистолетом  {self.gun}'
            f'и наносит {self.damage} урона')
        
class  Pet(Character):
    def __init__(self, name, damage, hp, ability, ):
        super().__init__(name, hp, damage,)

        self.ability = ability

    def attack(self):
        print(f'Маг {self.name} заклинает'
              f'и наносит {self.damage} урона')
        
warrior = Warrior(name="Alok", hp=200, damage=15, gun="Deagle")

pet = Pet(name="Марси", hp="не умереть", damage="не даёт урона", ability="неземная защита")

characters = [warrior, pet]

for character in characters:
    character.info()
    character.attack()
    print('------------')  