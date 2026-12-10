#No1
import string
import random

def random_user_id(): #1ee33d
    id = []
    for i in range(6):
        N_C = random.randint(1,2)
        if N_C == 1:
            id.append(str(random.choice(string.ascii_lowercase)))
        else:
            id.append(str(random.randint(0,9)))
    result = "".join(id)
    return result

#No2
def user_id_gen_by_user():
    length_id = int(input("Length of ID: "))
    amount_id = int(input("Amount of IDs generated: "))
    for x in range(amount_id):
        id = []
        for i in range(length_id):
            N_C = random.randint(1,2)
            if N_C == 1:
                id.append(str(random.choice(string.ascii_lowercase)))
            else:
                id.append(str(random.randint(0,9)))
        result = "".join(id)
        print(result)

#No3
def rgb_color_gen():
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)

    print(f"rgb({r},{g},{b})")

rgb_color_gen()