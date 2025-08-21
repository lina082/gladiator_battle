class Weapon:
    def __init__(self, name, base_damage):
        self.name = name
        self.base_damage = base_damage

class Gladiator:
    def __init__(self, name, life, attack_power, defend, force, weapon: Weapon):
        self.name = name
        self.life = life
        self.attack_power = attack_power
        self.force = force
        self.defend = defend
        self.weapon = weapon

    def attack(self, enemy, extra_damage=0):
        hit = self.weapon.base_damage + self.force + extra_damage
        damage = max(0, hit - enemy.defend)
        enemy.life -= damage
        print(f"{self.name} attacks with {self.weapon.name} to {enemy.name} and causes {damage} damage")
        return damage

    def status(self):
        print(f"{self.name} has {self.life} life.\n")

class GaliaTiger(Gladiator):
    def __init__(self):
        super().__init__("Galia of Tigris", life=70, attack_power=50,
                         force=280, defend=14, weapon=Weapon("Xtritus-9", 35))

    def attack(self, enemy, extra_damage=0, poison=False):
        damage = super().attack(enemy, extra_damage)
        if poison:
            enemy.life -= 3
            print(f"Galia of Tigris poisons {enemy.name} and takes away 3 lives")
        else:
            print(f"{enemy.name} resists, Galia must fight harder!")
        return damage

class Commodus(Gladiator):
    def __init__(self):
        super().__init__("Commodus", life=68, attack_power=45,
                         force=204, defend=20, weapon=Weapon("Rokilis-25X", 28))

    def attack(self, enemy, extra_damage=0, dangerous_animal=None):
        damage = super().attack(enemy, extra_damage)
        if dangerous_animal == "Angry Bull":
            enemy.life -= 5
            print(f"Commodus unleashes an {dangerous_animal} on {enemy.name}, extra -5 life!")
        else:
            print(f"{self.name} fights without tricks this time.")
        return damage

class Maximus(Gladiator):
    def __init__(self):
        super().__init__(
            "Maximus",
            life=120,
            attack_power=90,
            force=400,
            defend=40,
            weapon=Weapon("Gladius", 85)
        )
        self.rally_active = False

    def attack(self, enemy, extra_damage=0):

        if self.rally_active:
            print(f"{self.name} channels his inner fury with a Rally Cry!")
            extra_damage += 30
            self.rally_active = False

        damage = super().attack(enemy, extra_damage)
        return damage

    def rally_cry(self):
        self.rally_active = True
        print(f"{self.name} shouts a powerful Rally Cry! His next attack will be stronger!")

    def defend(self, damage):
        import random
        if random.random() < 0.2:
            print(f"{self.name} blocks the attack with his shield! No damage taken.")
            return 0

        elif random.random() < 0.15:
            counter = int(damage / 2)
            print(f"{self.name} counterattacks and reflects {counter} damage back!")
            return -counter

        return damage
