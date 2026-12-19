"""Haunted Mansion Ghost Hunt Board Game

Explore mansion rooms, collect clues and trap ghosts before midnight strikes.
Stdlib only. Run directly for a seeded autoplay demo.
"""
import math, random
from dataclasses import dataclass, field


@dataclass
class Player:
    health: int = 100
    energy: int = 80
    score: int = 0
    inventory: list = field(default_factory=list)

MOVES = ['silver bell', 'salt circle', 'old key', 'spirit camera']
CHALLENGES = ["a sudden setback", "a tricky decision", "rising pressure",
              "an unexpected opening", "a test of patience", "a bold opportunity"]

def choose_move(player, rng):
    if player.energy < 25: return "rest and recover"
    if player.health < 35 and player.inventory: return "use " + player.inventory.pop()
    return rng.choice(MOVES)

def play_round(player, round_no, rng):
    challenge = rng.choice(CHALLENGES)
    move = choose_move(player, rng)
    roll = rng.randint(1, 20)
    if move == "rest and recover":
        player.energy = min(100, player.energy + 35); gain = 0
        outcome = "recovered energy"
    elif move.startswith("use "):
        player.health = min(100, player.health + 22); gain = 5
        outcome = "steadied the situation"
    elif roll >= 12:
        gain = roll * 3; player.score += gain
        player.energy -= 12
        if rng.random() < 0.45: player.inventory.append(rng.choice(MOVES))
        outcome = "brilliant success"
    elif roll >= 6:
        gain = roll; player.score += gain; player.energy -= 10
        outcome = "partial progress"
    else:
        gain = 0; player.health -= rng.randint(6, 14); player.energy -= 8
        outcome = "it backfired"
    print(f"Round {round_no:2d} | {challenge:24s} | move: {move:20s} "
          f"roll {roll:2d} -> {outcome} (+{gain}) "
          f"[HP {max(player.health,0)} EN {max(player.energy,0)} score {player.score}]")
    return player.health > 0

def main():
    rng = random.Random(23); player = Player()
    print("Haunted Mansion Ghost Hunt Board Game - autoplay demo")
    print("The ghost hunter must trap all ghosts in 15 rounds.\n")
    for r in range(1, 16):
        if not play_round(player, r, rng):
            print("\nDefeated this time. Try a different strategy."); break
    else:
        verdict = "Legendary win!" if player.score >= 350 else "Victory!" if player.score >= 180 else "Narrow finish."
        print(f"\n{verdict} Final score {player.score}, health {player.health}, "
              f"items left {player.inventory or 'none'}")


STRATEGY_TIPS = [
    "Watch the trend, not just one round: patterns beat luck.",
    "Keep a reserve for emergencies instead of spending everything.",
    "Upgrade early when you can afford it; small gains compound.",
    "When pressure rises, protect safety before chasing score.",
    "Review the final report and change one decision next run.",
]

def difficulty_curve(rounds=10):
    """Return a simple rising difficulty curve for planning."""
    curve = []
    for r in range(1, rounds + 1):
        curve.append(round(1.0 + 0.18 * r + 0.012 * r * r, 2))
    return curve

def print_strategy_tips():
    print("\nStrategy tips:")
    for i, tip in enumerate(STRATEGY_TIPS, 1):
        print(f"  {i}. {tip}")
    print("Difficulty curve:", difficulty_curve())

if __name__ == "__main__":
    main()
    print_strategy_tips()
