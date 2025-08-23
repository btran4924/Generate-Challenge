from src.alien import Aliens
from src.invasion import Invasion
from src.attack import attack
from typing import List
import math
import pytest

@pytest.fixture
def testAliens():
    return [
        Aliens(3, 3),
        Aliens(3, 2),
        Aliens(2, 3),
        Aliens(2, 3),
        Aliens(3, 2),
        Aliens(2, 2),
        Aliens(1, 3),
        Aliens(2, 1),
        Aliens(1, 2),
        Aliens(1, 2),
        Aliens(2, 1),
        Aliens(1, 1)
    ]

@pytest.fixture
def testInvasion(testAliens: List[Aliens]):
    return Invasion(52, testAliens)


def testValues(testInvasion: Invasion):
    assert testInvasion.myHP == 52
    assert len(testInvasion.aliens) == 12

def testSortPower(testInvasion: Invasion):
    sorted_aliens = testInvasion.sortPower()
    assert sorted_aliens[0].hp + sorted_aliens[0].atk >= sorted_aliens[1].hp + sorted_aliens[1].atk
    assert sorted_aliens[1].hp + sorted_aliens[1].atk >= sorted_aliens[2].hp + sorted_aliens[2].atk

    # Test VOLLEY attack
def testVolleyAttack(testInvasion: Invasion):
    copytestInvasion = [Aliens(alien.hp, alien.atk) for alien in testInvasion.aliens]
    testAliens = []
    modFactor = testInvasion.myHP % len(testInvasion.aliens)

    remainingAliens = testInvasion.attack(attack.VOLLEY)

    for i in range(modFactor):
        copytestInvasion[i].attacked(1)
    for alien in copytestInvasion:
        if alien.hp > 0:
            testAliens.append(alien)

    assert len(remainingAliens) == len(testAliens)

    # Test FOCUS attack
def testFocusAttack(testInvasion: Invasion):
    copytestInvasion = [Aliens(alien.hp, alien.atk) for alien in testInvasion.aliens]
    testAliens = []
    factor = math.ceil(len(testInvasion.aliens) / 2)

    for i in range(factor):
        copytestInvasion[i].attacked(2)

    for alien in copytestInvasion:
        if alien.hp > 0:
            testAliens.append(alien)


    remainingAliens = testInvasion.attack(attack.FOCUS)

    assert [(alien.hp, alien.atk) for alien in remainingAliens] == [(1, 3), (1, 2), (1, 2), (1, 3), (2, 1), (1, 2), (1, 2), (2, 1), (1, 1)]

# Test SHOT attack
def testFocusShot(testInvasion: Invasion):
    remaining_aliens = testInvasion.attack(attack.SHOT)
    assert len(remaining_aliens) == len(testInvasion.aliens) - 1