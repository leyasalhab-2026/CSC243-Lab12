
scores = {}
teams = {}

with open("players.txt") as file:

    for line in file:

        if line.strip() == "":
            continue

        parts = line.split()

        name = parts[0]
        points = int(parts[1])
        team = parts[2]

        scores[name] = points

        if team not in teams:
            teams[team] = []

        teams[team].append(name)


print("Scores:", scores)
print("Teams:", teams)


def points_by_team(scores, teams):

    result = {}

    for team in teams:

        total = 0

        for player in teams[team]:
            total += scores[player]

        result[team] = total

    return result


print("Points by team:", points_by_team(scores, teams))
