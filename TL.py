import sys
import time
import random
from dataclasses import dataclass
import textwrap

print("Terra Legends : Mythos")
print("Welcome to Terra Legends Mythos, this is a text based adventure game where you make decision.")

username = input("Please enter your name adventurer : ")
opening1 = True

class Weapon:
    def __init__(self, name, atk, crit):
        self.name = name
        self.atk = atk
        self.crit = crit

class Armor:
    def __init__(self, name, hp, defense):
        self.name = name
        self.hp = hp
        self.defense = defense

class Accessory:
    def __init__(self, name, hp, atk, crit, defense):
        self.name = name
        self.hp = hp
        self.atk = atk
        self.defense = defense
        self.crit = crit

class Player:
    def __init__(self, name, hp, atk, crit, defense):
        self.name = name
        self.hp = hp
        self.atk = atk
        self.defense = defense
        self.crit = crit

        self.weapon = None
        self.armor = None
        self.accessory = None

    #equipping the equipment

    def equip_armor(self, armor):
        if self.armor:
            print(f"{self.armor.name} has been unequipped.")
        self.armor = armor
        print(f"{armor.name} has been equipped!")

    def equip_weapon(self, weapon):
        if self.weapon:
            print(f"{self.weapon.name} has been unequipped.")
        self.weapon = weapon
        print(f"{weapon.name} has been equipped.")

    def equip_accessory(self, accessory):
        if self.accessory:
            print(f"{self.accessory.name} has been unequipped.")
        self.accessory = accessory
        print(f"{accessory.name} has been equipped.")

    #Unequipping equipment

    def unequip_armor(self, armor):
        if not self.armor:
            print("You cannot unequipped your own skin.")
            return
        print(f"{self.armor.name} has been unequipped.")
        self.armor = None

    def unequip_weapon(self, weapon):
        if not self.weapon:
            print("You literally having nothing in your hands.")
            return
        print(f"{self.weapon.name} has been unequipped.")
        self.weapon = None

    def unequip_accessory(self, accessory):
        if not self.accessory:
            print("Huh? You tried to pull out your hair??")
            return
        print(f"{self.accessory.name} has been unequipped.")
        self.accessory = None

    #stats properties

    def hp(self):
        total = self.hp
        if self.armor: 
            total += self.hp
        if self.accessory: 
            total += self.hp
        return total
    
    def atk(self):
        total = self.atk
        if self.weapon: 
            total += self.atk
        if self.accessory: 
            total += self.atk
        return total
    
    def defense(self):
        total = self.defense
        if self.armor:
            total += self.defense
        if self.accessory:
            total += self.defense
        return total
    
    def crit(self):
        total = self.crit
        if self.weapon:
            total += self.crit
        if self.accessory:
            total += self.crit
        return total
    
    def stats(self):
        return{
            "hp: " : self.hp,
            "atk: " : self.atk,
            "def: " : self.defense,
            "crit: " : self.crit,
            "weapon: " : self.weapon,
            "armor: " : self.armor,
            "accessory: " : self.accessory,
        }

class Target:
    def __init__(self, name, hp, defense, atk, crit):
        self.name = name
        self.hp = hp
        self.defense = defense
        self.atk = atk
        self.crit = crit
    def damageDeal(self, target):
        base_damage = max(1, self.atk - target.defense)
        crit_chance = self.crit
        crit_damage = random.random() < (crit_chance / 100)

        if crit_damage:
            damage = int(base_damage * (self.crit / 100))
            print("Critical Hit!")
        else:
            damage = base_damage

MainCharacter = Player(username, 100, 5, 0, 0)
Sword1 = Weapon("Rusted Sword", 5, 10)
Sword2 = Weapon("Basic Sword", 5, 5)
Bow1 = Weapon("Wooden Bow", 10, 20)

if opening1 == True:
    print("Hello ", username)
    time.sleep(1)
    print("Such a wonderful name...")
    time.sleep(1)
    print(username)
    time.sleep(1)
    print("Now you are an elf warrior...")
    time.sleep(2)
    print("You woke up and you don't know what's happening...")
    time.sleep(2)
    print("You have a cyan hair and a mysterious background")
    time.sleep(2)
    print("But don't worry...")
    time.sleep(2)
    print("You will encounter a friend along the way...")
    time.sleep(2)
    print("So, good luck over there...")
    time.sleep(2)
    opening2 = True

if opening2 == True:
    time.sleep(3)
    print(".")
    time.sleep(1)
    print("..")
    time.sleep(2)
    print("...")
    time.sleep(3)
    print("You woke up in the middle of a forest...")
    time.sleep(1)
    print("Your vision are hazy and you do not remember a thing...")
    time.sleep(1)
    print("There... You saw a sword, it's not much but you decided to bring it with you anyway.")
    MainCharacter.equip_weapon(Sword1)
    time.seep(3)



