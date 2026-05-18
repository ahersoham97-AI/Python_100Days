#there is no block scope in python
game_level =10
enemies = ["Skeleton","Zombie","Alien"]

def create_enemy():
    new_enemy=""
    if game_level < 7:
        new_enemy = enemies[0]
    print(new_enemy)