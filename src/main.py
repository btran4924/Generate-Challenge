from src.invasion import Invasion
from src.alien import Aliens
from src.tactic import Tactic
from typing import List, Dict
import http.client
from dotenv import load_dotenv
import os
import json


load_dotenv()
ID = os.getenv('ID')


# APIClient handles GET/POST API requests
class APIClient:
    def __init__(self, host: str, client_id: str):
        self.conn = http.client.HTTPSConnection(host)
        self.client_id = client_id

    def health_check(self) -> str:
        self.conn.request("GET", "/healthcheck")
        return self._read_response()

    def get_challenges(self) -> List[dict]:
        request = f"/api/v1/challenge/backend/{self.client_id}/aliens"
        self.conn.request("GET", request)
        return json.loads(self._read_response())

    def submit_solution(self, payload: List[dict]) -> str:
        request = f"/api/v1/challenge/backend/{self.client_id}/aliens/submit"
        headers = {'Content-type': 'application/json'}
        self.conn.request("POST", request, json.dumps(payload), headers)
        return self._read_response()

    def _read_response(self) -> str:
        response = self.conn.getresponse()
        return response.read().decode("utf-8")


# Solver Logic
def solve_invasion(my_hp: int, alien_data: List[dict]) -> Dict:
    aliens = [Aliens(alien['hp'], alien['atk']) for alien in alien_data]
    tactic_solver = Tactic(Invasion(my_hp, aliens))
    max_hp, path, num_moves = tactic_solver.chooseTactic()

    # Simulate moves along chosen path
    update_hp, remaining_aliens = simulate_path(my_hp, aliens, path)

    return {
        'remainingHP': update_hp,
        'remainingAliens': len(remaining_aliens),
        'commands': [atk.value for atk in path]
    }

# Simulates attack pattern to verify and retrieve final state.
def simulate_path(my_hp: int, aliens: List[Aliens], path) -> (int, List[Aliens]):
    update_hp = my_hp
    next_state = Invasion(update_hp, aliens)

    for move in path:
        update_hp, new_aliens, _ = next_state.attempt(move, update_hp, next_state.aliens)
        next_state = Invasion(update_hp, new_aliens)

    return update_hp, next_state.aliens


# Challenge Processing Pipeline
def process_challenges(challenges: List[dict]) -> List[dict]:
    results = []

    for invasion in challenges:
        challenge_id = invasion.get('challengeID')
        my_hp = invasion.get('hp')
        alien_data = invasion.get('aliens')

        solution = solve_invasion(my_hp, alien_data)

        results.append({
            'challengeID': challenge_id,
            'state': solution
        })

    return results

# Main Function
def main():
    client = APIClient("challenge.generatenu.com", ID)

    print("Health Check:", client.health_check())

    challenges = client.get_challenges()

    solutions = process_challenges(challenges)

    response = client.submit_solution(solutions)
    print("Submission response:", response)


main()
