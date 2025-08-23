from src.alien import Aliens
from src.attack import attack
from typing import List
import math

# Invasion Class, 2 Params: myHP (int) and aliens (List: Aliens)
# Used to represent Invasions
class Invasion:

    def __init__(self, myHP: int, aliens: List[Aliens]):
        self.myHP = myHP
        self.aliens = aliens
        self.aliens = self.sortPower()

    # Sorts aliens by Power Level in Descending Order
    def sortPower(self):
        return sorted(self.aliens, key=lambda aliens: (aliens.hp + aliens.atk), reverse=True)
    
    # Sends an attack based on enum response
    def attack(self, type: attack):
        newAliens = [Aliens(alien.hp, alien.atk) for alien in self.aliens]
        if type == attack.VOLLEY:
            num = self.myHP % len(newAliens)
            return self.volleys(newAliens, num, 1)
        elif type == attack.FOCUS:
            num = math.ceil(len(newAliens) / 2)
            return self.volleys(newAliens, num, 2)
        elif type == attack.SHOT:
            return newAliens[1:]
    
    # Initiates a volley attack based on what enum was declared.
    def volleys(self, aliens: List[Aliens], num: int, dmg: int):
        remaining = []
        for i in range(num):
            aliens[i].attacked(dmg)
        
        for alien in aliens:
            if alien.hp > 0:
                remaining.append(alien)        
        return remaining

    # Attempts a single attack instance and returns the new HP, remaining aliens, and number of moves executed.
    def attempt(self, type, myHP: int, aliens: List[Aliens]):
        newAliens = [Aliens(alien.hp, alien.atk) for alien in aliens]
        if type == attack.VOLLEY:
            res = Invasion(myHP, newAliens).attack(attack.VOLLEY)
            return (myHP - sum(alien.atk for alien in res), res, len(res))
        elif type == attack.FOCUS:
            res = Invasion(myHP, newAliens).attack(attack.FOCUS)
            return (myHP - sum(alien.atk for alien in res), res, len(res))
        elif type == attack.SHOT:
            res = Invasion(myHP, newAliens).attack(attack.SHOT)
            return (myHP - sum(alien.atk for alien in res), res, len(res))
    