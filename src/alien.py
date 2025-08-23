#!/usr/bin/env python3

# Alien Class: 2 Params: HP and ATK
# Used to represent Aliens in an invasion
class Aliens:
    def __init__(self, hp, atk):
        self.hp = hp
        self.atk = atk

    def attacked(self, dmg: int):
        self.hp = self.hp - dmg
            
