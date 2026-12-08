import math

#No1
def two_numbers(a,b):
    return (a+b)

#No2
def areacircle(c):
    return(math.pi*c*c)

#No3
def add_all_nums(*nums):
    sum = 0
    for num in nums:
        if type(num) == int:
            sum += num
        else:
            print("Error not a number")
            
    return sum

#No4
def convert_celsius_to_fahrenheit(temp):
    return((temp*9/5)+32)

#No5
def check_season(month):
    if month in ("september", "october", "november"):
        return "Autumn" 
    elif month in ("december", "january", "february"):
        return "Winter"
    elif month in ("march", "april", "may"):
        return "Spring"
    else:
        return "Summer"

#No6
def calculate_slope(x1,y1,x2,y2):
    if x2-x1 == 0:
        return False
    else:
        slope = (y2-y1)/(x2-x1)
        return slope

#No7
def solve_quadratic_eqn(a,b,c):
    #Discriminant Determination
    Discriminant = b**2 - 4*a*c

    #Case 1, if D < 0, 2 imaginary roots
    if Discriminant < 0:
        return "Discriminant is less than 0"
    #Case 2, if D < 0, 2 real roots  
    elif Discriminant > 0:
        x1 = (-b + math.sqrt(Discriminant))/(2*a)
        x2 = (-b - math.sqrt(Discriminant))/(2*a)
        return x1,x2
    #Case 3, if D = 0, 1 real root
    elif Discriminant == 0:
        x = -b/(2*a)
        return x
    else:
        return False

#No8
def print_list(item: list):
    for values in item:
        print(values)

MyNumbers = [1,2,3,4,5]

#No9
def reverse_list(item: list):
    reversed_list = []
    indexno = len(item)
    for x in range(indexno,0, -1):
        reversed_list.append(item[x-1])
    print(reversed_list)

letters = ["A", "B", "C", "D", "E"]

#No10
def capitalize_list_items(item: list):
    indexn = len(item)
    for z in range(indexn):
        item[z] = item[z].upper()
    print(item)

letters = ["a", "b", "c", "d", "e"]


#No11
def add_item(val1 : list, val2):
    val1.append(val2)
    return val1

food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']

#No12
def remove_item(val1 : list):
    finalindex = len(val1)
    del val1[finalindex-1]
    return val1

numbers = [2, 3, 7, 9]

#No13
def sum_of_numbers(num : int):
    total = 0
    for i in range(1,num+1):
        total += i
    return total

#No14
def sum_of_odds(num : int):
    total = 0
    for i in range(1,num+1):
        if i % 2 != 0:
            total += i
    return total

print(sum_of_odds(5))

#No15
def sum_of_evens(num : int):
    total = 0
    for i in range(1,num+1):
        if i % 2 == 0:
            total += i
    return total

print(sum_of_evens(5))