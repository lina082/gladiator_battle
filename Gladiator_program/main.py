from Gladiator_program.gladiators import GaliaTiger, Commodus, Maximus
from Gladiator_program.functions_gladiator import battle

galia = GaliaTiger()
commodus = Commodus()
maximus = Maximus()

print(" **+ START THE FIGHT ***")
battle(galia, commodus)
battle(maximus, galia)
