import random

#No1
def list_of_hexa_colors():
    colours = []
    amount_colours = int(input("Hex colours generated: "))
    for j in range(amount_colours):
        id = []
        for i in range(6):
            N_C = random.randint(1,2)
            if N_C == 1:
                id.append(str(random.choice("abcdef")))
            else:
                id.append(str(random.randint(0,9)))
        result = "".join(id)
        colours.append(f"#{result}")
        
    return colours

#No2
def list_of_rgb_colors():
    rgbs = []
    amount_rgb = int(input("RGBs generated: "))
    for j in range(amount_rgb):
        id = []
        for i in range(3):
            val = random.randint(0,255)
            id.append(str(val))
        result = ", ".join(id)
        rgbs.append(f"({result})")

    return rgbs

#No3
def generate_colors(type, amount : int):
    if type == "hexa":
        colours = []
        for j in range(amount):
            id = []
            for i in range(6):
                N_C = random.randint(1,2)
                if N_C == 1:
                    id.append(str(random.choice("abcdef")))
                else:
                    id.append(str(random.randint(0,9)))
            result = "".join(id)
            colours.append(f"#{result}")
        print(colours)
    
    elif type == "rgb":
        rgbs = []
        for j in range(amount):
            id = []
            for i in range(3):
                val = random.randint(0,255)
                id.append(str(val))
            result = ", ".join(id)
            rgbs.append(f"rgb({result})")
        print(rgbs)