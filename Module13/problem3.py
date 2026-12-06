from pathlib import Path

players = {}
with open(Path(__file__).with_name('players.txt'), 'r') as file:
    for line in file:
        name, average = line.strip().split(',')
        players[name] = float(average)

def print_players(players):
    print(f"{'Player':<15}{'Average':>10}")
    for name, average in players.items():
        print(f'{name:<15}{average:>10.3f}')

print_players(players)
