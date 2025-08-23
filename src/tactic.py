from src.alien import Aliens
from src.invasion import Invasion
from src.attack import attack

class Tactic:
    def __init__(self, invasion: Invasion):
        self.invasion = invasion
        self.myHP = invasion.myHP

    def chooseTactic(self):
        memory = {}

        def dp(invasion: Invasion):
            state = (tuple((alien.hp, alien.atk) for alien in invasion.aliens), invasion.myHP)
            if state in memory:
                return memory[state]

            # Base case: no aliens left, survived
            if not invasion.aliens:
                return [(invasion.myHP, [])]  # HP, path

            # Base case: dead
            if invasion.myHP <= 0:
                return []  # Impossible path

            allSurvivals = []

            for attackType in [attack.VOLLEY, attack.FOCUS, attack.SHOT]:
                newAliens = invasion.attack(attackType)
            
                nextHP = invasion.myHP - sum(alien.atk for alien in newAliens)
                nextInvasion = Invasion(nextHP, newAliens)
                survivals = dp(nextInvasion)
                for remainingHP, path in survivals:
                    allSurvivals.append((remainingHP, path + [attackType]))
                
            memory[state] = allSurvivals
            return allSurvivals
        # Start DP with initial aliens and HP
        
        survivals = dp(Invasion(self.myHP, [Aliens(alien.hp, alien.atk) for alien in self.invasion.aliens]))
        survivingPaths = [result for result in survivals if result[0] > 0]
        if survivingPaths:
            maxHP = max(survivingPaths, key=lambda x: x[0])[0]
            bestPaths = [path for hp, path in survivingPaths if hp == maxHP]
            moves = len(bestPaths[0]) if bestPaths else 0
            return [maxHP, bestPaths[0], moves]
        else:
            print("No surviving path!")
            return []

