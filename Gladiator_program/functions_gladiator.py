def battle(gladiator1, gladiator2):
    turn =1
    while gladiator1.life > 0 and gladiator2.life > 0:
        print(f"\n--- Turn {turn} ---")

        gladiator1.attack(gladiator2)
        if gladiator2.life <= 0:
            print(f"{gladiator2.name} has fallen! Roma is crying for him! So, our winner is {gladiator1.name} !")
            break

        gladiator2.attack(gladiator1)
        if gladiator1.life <= 0:
            print(f"{gladiator1.name} has fallen! Our winner is {gladiator2.name}, Romans he´s our Gladiator!")
            break

        turn += 1
