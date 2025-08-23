from enum import Enum

# Enum of 3 different attacks: volley, focusedVolley, focsedShot
# Used in server response in order.
class attack(Enum):
    VOLLEY = "volley"
    FOCUS = "focusedVolley"
    SHOT = "focusedShot"