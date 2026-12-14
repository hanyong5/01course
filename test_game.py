import random

import streamlit as st


class Character:
    def __init__(self, name, power):
        self.name = name
        self.power = power
        self.hp = 100

    def attack(self, target):
        if not self.is_alive() or not target.is_alive():
            return 0
        damage = min(target.hp, self.power)
        target.hp -= damage
        return damage

    def heal(self):
        if not self.is_alive():
            return 0
        amount = min(100 - self.hp, 20)
        self.hp += amount
        return amount

    def is_alive(self):
        return self.hp > 0


def living(team):
    return [member for member in team if member.is_alive()]


def new_game():
    state = st.session_state
    state.allies = [Character("용사", 20), Character("힐러", 10)]
    state.monsters = [Character("몬스터1", 15), Character("몬스터2", 12)]
    state.actor = 0
    state.round_no = 1
    state.history = []


def record(message):
    state = st.session_state
    state.history.append(f"{state.round_no}턴 · {message}")


def strike(attacker, target):
    damage = attacker.attack(target)
    result = "" if target.is_alive() else " (전투 불능)"
    record(f"{attacker.name} → {target.name}  ⚔️ 체력 -{damage}{result}")


def play_turn(actor_index, target_index, healing=False):
    state = st.session_state
    allies, monsters = state.allies, state.monsters
    actor = allies[actor_index]
    if actor_index != state.actor or not actor.is_alive() or not living(monsters):
        return

    if healing:
        target = allies[target_index]
        if actor_index != 1 or not target.is_alive() or target.hp == 100:
            return
        amount = target.heal()
        record(f"힐러 → {target.name}  💚 체력 +{amount}")
    else:
        target = monsters[target_index]
        if not target.is_alive():
            return
        strike(actor, target)

    if not living(monsters):
        return

    # 용사가 행동한 뒤 힐러가 살아 있으면 힐러의 선택을 기다린다.
    if actor_index == 0 and allies[1].is_alive():
        state.actor = 1
        return

    # 먼저 공격한 몬스터가 아군을 쓰러뜨릴 수 있으므로 매번 대상을 다시 고른다.
    for monster in living(monsters):
        targets = living(allies)
        if not targets:
            return
        strike(monster, random.choice(targets))

    if living(allies):
        state.round_no += 1
        state.actor = 0 if allies[0].is_alive() else 1


def show_status(character, icon, active=False):
    label = " · 내 차례" if active else ""
    st.markdown(f"**{icon} {character.name}{label}**")
    st.progress(character.hp, text=f"체력 {character.hp} / 100")
    st.caption(f"공격력 {character.power}" if character.is_alive() else "전투 불능")


def main():
    st.set_page_config(page_title="숲의 결투", page_icon="🌲")
    state = st.session_state
    if "allies" not in state:
        new_game()

    allies, monsters = state.allies, state.monsters
    won = not living(monsters)
    finished = won or not living(allies)
    actor = allies[state.actor]

    title, restart = st.columns([3, 1])
    title.title("🌲 숲의 결투")
    restart.button("다시 시작", on_click=new_game, width="stretch")
    st.write("용사 → 힐러 → 몬스터 순서로 진행합니다. 각 몬스터는 살아 있는 아군 중 한 명을 무작위로 공격합니다.")

    if won:
        st.success(f"🏆 승리! {state.round_no}턴 만에 몬스터 두 마리를 모두 쓰러뜨렸습니다.")
    elif finished:
        st.error(f"패배! {state.round_no}턴에 아군이 모두 쓰러졌습니다.")
    else:
        guide = "공격할 몬스터를 선택하세요." if state.actor == 0 else "몬스터를 공격하거나 아군 한 명을 회복하세요."
        st.info(f"**{state.round_no}턴 · {actor.name} 차례**　{guide}")

    friends, enemies = st.columns(2)
    for i, ally in enumerate(allies):
        with friends.container(border=True):
            show_status(ally, ["🛡️", "🌿"][i], not finished and state.actor == i)
            st.button(f"{ally.name} 회복 +20", on_click=play_turn, args=(1, i, True),
                      disabled=finished or state.actor != 1 or ally.hp in (0, 100),
                      width="stretch")

    for i, monster in enumerate(monsters):
        with enemies.container(border=True):
            show_status(monster, ["👹", "🟢"][i])
            st.button(f"{monster.name} 공격", on_click=play_turn, args=(state.actor, i),
                      type="primary", disabled=finished or not monster.is_alive(),
                      width="stretch")

    st.subheader("전투 기록")
    if state.history:
        with st.container(height=180):
            for event in reversed(state.history):
                st.write(event)
    else:
        st.caption("용사가 첫 공격을 하면 여기에 기록됩니다.")


if __name__ == "__main__":
    main()

