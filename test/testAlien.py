from src.alien import Aliens
from typing import List
import pytest


@pytest.fixture
def testAliens():
    return [
        Aliens(3, 3),
        Aliens(100, 100),
        Aliens(40, 3),
        Aliens(3, 40)
    ]

@pytest.fixture
def testEdgeAliens():
    return [
        Aliens(0, 1),
        Aliens(1, 0)
    ]

def testHP(testAliens: List[Aliens]):
    a1, a2, a3, a4 = testAliens
    assert a1.hp == 3
    assert a2.hp == 100
    assert a3.hp == 40
    assert a4.hp == 3

def testATK(testAliens: List[Aliens]):
    a1, a2, a3, a4 = testAliens
    assert a1.atk == 3
    assert a2.atk == 100
    assert a3.atk == 3
    assert a4.atk == 40

def testEdge(testEdgeAliens: List[Aliens]):
    a1, a2 = testEdgeAliens
    assert a1.hp == 0
    assert a1.atk == 1
    assert a2.hp == 1
    assert a2.atk == 0
