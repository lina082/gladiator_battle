import streamlit as st
import random

# -------------------------
# Clases base
# -------------------------
class Weapon:
    def __init__(self, name, base_damage):
        self.name = name
        self.base_damage = base_damage

class Gladiator:
    def __init__(self, name, life, attack_power, defend, force, weapon: Weapon):
        self.name = name
        self.life = life
        self.attack_power = attack_power
        self.force = force
        self.defend = defend
        self.weapon = weapon

    def attack(self, enemy, extra_damage=0):
        hit = self.weapon.base_damage + self.force + self.attack_power + extra_damage
        damage = max(0, hit - enemy.defend)
        enemy.life -= damage
        return damage

    def status(self):
        return f"{self.name} has {self.life} life."

# -------------------------
# Gladiadores especiales
# -------------------------
class GaliaTiger(Gladiator):
    def __init__(self):
        super().__init__("Galia of Tigris", life=70, attack_power=50,
                         force=280, defend=14, weapon=Weapon("Xtritus-9", 35))

    def attack(self, enemy, extra_damage=0, poison=False):
        damage = super().attack(enemy, extra_damage)
        effect = ""
        if poison:
            enemy.life -= 3
            effect = f"☠️ Poison! {enemy.name} loses extra 3 life."
        else:
            effect = f"{enemy.name} resists, Galia must fight harder!"
        return damage, effect

class Commodus(Gladiator):
    def __init__(self):
        super().__init__("Commodus", life=68, attack_power=45,
                         force=204, defend=20, weapon=Weapon("Rokilis-25X", 28))

    def attack(self, enemy, extra_damage=0, dangerous_animal=None):
        damage = super().attack(enemy, extra_damage)
        effect = ""
        if dangerous_animal == "Angry Bull":
            enemy.life -= 5
            effect = f"🐂 Commodus unleashes an Angry Bull! -5 life to {enemy.name}."
        else:
            effect = f"{self.name} fights without tricks this time."
        return damage, effect

class Maximus(Gladiator):
    def __init__(self):
        super().__init__("Maximus", life=120, attack_power=90,
                         force=400, defend=40, weapon=Weapon("Gladius", 85))
        self.rally_active = False

    def attack(self, enemy, extra_damage=0):
        efekt = ""
        if self.rally_active:
            extra_damage += 30
            efekt = f"🔥 Rally Cry empowered attack!"
            self.rally_active = False
        damage = super().attack(enemy, extra_damage)
        return damage, efekt

    def rally_cry(self):
        self.rally_active = True
        return f"{self.name} shouts a powerful Rally Cry! His next attack will be stronger!"

    def block(self, damage):
        if random.random() < 0.2:
            return 0, f"{self.name} blocks the attack with his shield! 🛡️"
        elif random.random() < 0.15:
            counter = int(damage / 2)
            return -counter, f"{self.name} counterattacks and reflects {counter} damage back! ⚡"
        return damage, ""

# -------------------------
# Diccionario de gladiadores
# -------------------------
GLADIATORS = {
    "Maximus": Maximus,
    "Commodus": Commodus,
    "GaliaTiger": GaliaTiger,
}

# -------------------------
# Selección de gladiadores
# -------------------------
st.title("⚔️ Gladiator Battle Arena ⚔️")

col_select = st.columns(2)
with col_select[0]:
    g1_name = st.selectbox("Choose Gladiator 1", list(GLADIATORS.keys()), index=0)
with col_select[1]:
    g2_name = st.selectbox("Choose Gladiator 2", list(GLADIATORS.keys()), index=1)

# Inicializar gladiadores en sesión
if "g1" not in st.session_state or st.session_state.g1.name != g1_name:
    st.session_state.g1 = GLADIATORS[g1_name]()
if "g2" not in st.session_state or st.session_state.g2.name != g2_name:
    st.session_state.g2 = GLADIATORS[g2_name]()

g1 = st.session_state.g1
g2 = st.session_state.g2

# -------------------------
# Interfaz de estado
# -------------------------
col1, col2 = st.columns(2)
with col1:
    st.subheader(g1.name)
    st.progress(max(0, g1.life) / g1.life if g1.life > 0 else 0)
    st.write(f"❤️ Life: {g1.life}")

with col2:
    st.subheader(g2.name)
    st.progress(max(0, g2.life) / g2.life if g2.life > 0 else 0)
    st.write(f"❤️ Life: {g2.life}")

st.write("---")

# -------------------------
# Acciones de batalla
# -------------------------
if st.button(f"👊 {g1.name} Attack"):
    if isinstance(g1, GaliaTiger):
        dmg, effect = g1.attack(g2, poison=True)
    elif isinstance(g1, Commodus):
        dmg, effect = g1.attack(g2, dangerous_animal="Angry Bull")
    else:
        dmg, effect = g1.attack(g2)
    st.write(f"{g1.name} attacks {g2.name} causing **{dmg}** damage. {effect}")

if st.button(f"👊 {g2.name} Attack"):
    if isinstance(g2, GaliaTiger):
        dmg, effect = g2.attack(g1, poison=True)
    elif isinstance(g2, Commodus):
        dmg, effect = g2.attack(g1, dangerous_animal="Angry Bull")
    else:
        dmg, effect = g2.attack(g1)
    st.write(f"{g2.name} attacks {g1.name} causing **{dmg}** damage. {effect}")

# -------------------------
# Reset
# -------------------------
if st.button("🔄 Reset Battle"):
    st.session_state.g1 = GLADIATORS[g1_name]()
    st.session_state.g2 = GLADIATORS[g2_name]()
    st.rerun()


