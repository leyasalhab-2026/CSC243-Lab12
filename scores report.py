
records = []

try:
    with open("scores.txt") as file:

        for line in file:
            parts = line.strip().split(",")

            name = parts[0]

            try:
                score = int(parts[1])
                records.append((name, score))

            except ValueError:
                continue

except FileNotFoundError:
    print("File not found.")


# Find Karim's score
for name, score in records:
    if name == "Karim":
        print(score)


# Count valid scores
print(len(records))


# Update Maya's score
for i in range(len(records)):
    if records[i][0] == "Maya":
        records[i] = ("Maya", 88)


# Remove Nour
records = [record for record in records if record[0] != "Nour"]


# Rewrite scores.txt
with open("scores.txt", "w") as file:
    for name, score in records:
        file.write(f"{name},{score}\n")


# Create pass.txt
with open("pass.txt", "w") as file:
    for name, score in records:
        if score >= 60:
            file.write(name + "\n")
