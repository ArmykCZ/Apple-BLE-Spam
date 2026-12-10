import random
from list import zarizeni, akce

def random_akce():
    moznost = [zarizeni(), akce()]
    funkce = random.choice(moznost)
    return funkce
if __name__ == "__main__":
    random_akce()
