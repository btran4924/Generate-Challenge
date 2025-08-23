from src.alien import Aliens
from src.invasion import Invasion
from src.tactic import Tactic
from src.attack import attack
from typing import List
import pytest


@pytest.fixture
def testAliens():
    return [
        Aliens(3, 3),
        Aliens(3, 3),
        Aliens(2, 3),
        Aliens(2, 3),
        Aliens(3, 2),
        Aliens(3, 2),
        Aliens(3, 2),
        Aliens(3, 2),
        Aliens(1, 3),
        Aliens(1, 3),
        Aliens(2, 2),
        Aliens(2, 2),
        Aliens(3, 1),
        Aliens(3, 1),
        Aliens(3, 1),
        Aliens(1, 2),
        Aliens(1, 2),
        Aliens(2, 1),
        Aliens(2, 1),
        Aliens(1, 1)
    ]

@pytest.fixture
def testInvasion(testAliens: List[Aliens]):
    return Invasion(67, testAliens)

@pytest.fixture
def testTactic(testInvasion: Invasion):
    return Tactic(testInvasion)

def testChooseTactic(testTactic: Tactic, testInvasion: Invasion):
    maxHP, path, numMoves = testTactic.chooseTactic()
    # if path:
    #     assert isinstance(path, list)
    #     assert all(isinstance(p, tuple) and len(p) == 3 for p in path)
        # assert all(isinstance(p[0], int) and isinstance(p[1], list) and isinsance(p[2], int) for p in path)
    
    print(maxHP, path, numMoves)
    
    
    # atk1 = testInvasion.attack(attack.FOCUS)
    # remainingHP = testInvasion.myHP - sum(alien.atk for alien in atk1)
    # print([(alien.hp, alien.atk) for alien in atk1], remainingHP)
    # atk2 = Invasion(remainingHP, atk1).attack(attack.VOLLEY)
    # remainingHP = remainingHP - sum(alien.atk for alien in atk2)
    # print([(alien.hp, alien.atk) for alien in atk2], remainingHP)
    # atk3 = Invasion(remainingHP, atk2).attack(attack.VOLLEY)
    # remainingHP = remainingHP - sum(alien.atk for alien in atk3)
    # print([(alien.hp, alien.atk) for alien in atk3], remainingHP)
    # atk4 = Invasion(remainingHP, atk3).attack(attack.SHOT)
    # remainingHP = remainingHP - sum(alien.atk for alien in atk4)
    # print([(alien.hp, alien.atk) for alien in atk4], remainingHP)
    # assert remainingHP == 31

    