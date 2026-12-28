import random

num_of_scrm = random.randint(18, 20)

scrm = ["F", "F'", "B", "B'", "R", "R'", "L", "L'", "U", "U'", "D", "D'"]

print(num_of_scrm)

scramble_list = []

while len(scramble_list) < num_of_scrm:
    
    scramble = random.choice(scrm)

    if len(scramble_list) == 0:
        scramble_list.append(scramble)

    else:
        previous = scramble_list[-1]
        counter = previous + "'" if "'" not in previous else previous.replace("'", "")

        if scramble == previous:
            pass
        elif scramble == counter:
            pass
        else:
            scramble_list.append(scramble)

for i in range(len(scramble_list)):
    print(scramble_list[i], end = " ")
