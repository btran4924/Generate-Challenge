# Generate-Challenge

Technical Challenge: Build Alien Invasion Challenge

- Alien is a JSON Object with HP and ATK
- Invasion is a JSON ARRAY of ALIEN.
- POWER is the sum of ALIEN HP and ATK (remaining)

## Tech Specs:

ALIEN:
{
    HP: (INT),
    ATK: (INT)
}
Invasion:
[Alien1, Alien2, Alien3]

POWER: represented outside of ALIEN class, should be represented by an external variable or private field/function.
- External variable, would need to updated every time an attack is struck
- Private field/function caluculates value as needed, but might be calling a lot
- *Plan A* Can run external variable, and call update as needed to reduce time.

## Commands:
"volley" - Targets the number of aliens sorted by descending POWER decided by taking your remaining HP modulo the remaining number of aliens, dealing 1 HP.

- Effective at dealing with big waves of aliens, but if curr_health of player >= # of aliens, ineffective.
- Best case scenario is when: 1/2 # of aliens <= curr_health <= # of aliens.

"focusedVolley" - Targets half of the remaining aliens, rounded up and sorted by descending POWER, dealing 2 HP.

- Guarantees that half the aliens will be dealt +2.
- Best case scenario usage is when curr_health <= # of aliens.

"focusedShot" - Targets the alien with the highest POWER, killing them instantly.

- Guarantees that highest POWER alien is destroyed.
- Best case scenario is when highest POWER alien at certain thresholds meet requirementto destroy.

Invasions are over when no aliens left or you die.

Grading based on:
1. amount of aliens left after death
2. remaining HP
3. least amount of commands used.

## Setup:
2 classes: Aliens and Invasion

Aliens init:
- hp: int
- atk: int

Invasion init:
- hp: int (representing player HP)
- aliens: sorted(List(Aliens)) (by power)

## Approach:
After looking at the API documentation, the aliens will have a maximum HP/ATK score of 3.

Maximum POWER score of 6, with 3 HP and 3 ATK.

Initial approach thought was an exhaustive search method for the best case scenario with DP (memoization) to avoid redundancy.

State Representation of (hp, aliens[]):
- Base cases:(0, aliens) (death), (hp, empty set) (invasion victory)

I run a simulation of each move, prioritizing HP
- Better survivability
- Increased scoring

Determine which method to take:
Basing on dp may be effective, but some pruning must be availible.

- Best Case for Volley: when HP % Aliens >= 1/2 Aliens,
- Best Case for focusedVolley: when HP % Aliens < 1/2 Aliens
- Best Case for focusedShot: 1-3 Aliens at 5+ POWER.





