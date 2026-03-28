#!/usr/bin/env python3
"""prisoners_dilemma - Iterated Prisoner's Dilemma tournament."""
import argparse, random

PAYOFFS = {("C","C"): (3,3), ("C","D"): (0,5), ("D","C"): (5,0), ("D","D"): (1,1)}

def always_cooperate(history, opp_history): return "C"
def always_defect(history, opp_history): return "D"
def tit_for_tat(history, opp_history): return opp_history[-1] if opp_history else "C"
def random_choice(history, opp_history): return random.choice(["C", "D"])
def grudger(history, opp_history): return "D" if "D" in opp_history else "C"
def pavlov(history, opp_history):
    if not history: return "C"
    return history[-1] if PAYOFFS[(history[-1], opp_history[-1])][0] >= 3 else ("D" if history[-1] == "C" else "C")
def suspicious_tft(history, opp_history): return opp_history[-1] if opp_history else "D"

STRATEGIES = {"cooperate": always_cooperate, "defect": always_defect, "tit-for-tat": tit_for_tat,
              "random": random_choice, "grudger": grudger, "pavlov": pavlov, "sus-tft": suspicious_tft}

def play_match(s1, s2, rounds=200):
    h1, h2, score1, score2 = [], [], 0, 0
    for _ in range(rounds):
        m1, m2 = s1(h1, h2), s2(h2, h1)
        p1, p2 = PAYOFFS[(m1, m2)]
        score1 += p1; score2 += p2; h1.append(m1); h2.append(m2)
    return score1, score2

def tournament(rounds=200):
    names = list(STRATEGIES.keys())
    scores = {n: 0 for n in names}
    print(f"{'':>12s}", end="")
    for n in names: print(f"{n:>10s}", end="")
    print()
    for n1 in names:
        print(f"{n1:>12s}", end="")
        for n2 in names:
            s1, s2 = play_match(STRATEGIES[n1], STRATEGIES[n2], rounds)
            scores[n1] += s1; scores[n2] += s2
            print(f"{s1:>10d}", end="")
        print()
    print(f"\n{'Rankings':>12s}")
    for name, score in sorted(scores.items(), key=lambda x: -x[1]):
        print(f"  {name:>12s}: {score}")

def main():
    p = argparse.ArgumentParser(description="Prisoner's Dilemma tournament")
    p.add_argument("-r", "--rounds", type=int, default=200)
    p.add_argument("--match", nargs=2, help="Play specific match")
    args = p.parse_args()
    if args.match:
        s1, s2 = STRATEGIES[args.match[0]], STRATEGIES[args.match[1]]
        sc1, sc2 = play_match(s1, s2, args.rounds)
        print(f"{args.match[0]}: {sc1}, {args.match[1]}: {sc2}")
    else:
        tournament(args.rounds)

if __name__ == "__main__":
    main()
