import math
import keyword
import runpy

#No1
def is_prime(item : int):
    if item < 2:
        return "Is not a prime"
    else:
        prime = True
        limit = int(math.sqrt(item))        
        for i in range(2,limit+1):
            if item % i == 0:
                prime = False
                break 

    if prime == True:
        return "Is prime"
    else:
        return "Is not prime"

#No2
def check_unique(item : list):
    length = len(item)
    for items in item:
        occurence = 0
        for i in range(length):
            if items == item[i]:
                occurence += 1
            else:
                pass
        if occurence >= 2:
            return "Items in list is not unique"
    return "All items in list is unique"
    
names = ["Soren", "Imani", "Caspian", "Leilani", "Matteo"]
check_unique(names)

#No3
def check_datatype(item : list):
    length = len(item)
    for i in range(1,length):
        if type(item[0]) != type(item[i]):
            return "Datatypes in list different"

    return "All items in list is same datatype"
    
names = ["Soren", "Imani", "Caspian", "Leilani", 2]

#No4
def python_var_valid(item):
    if " " in item or "-" in item or item[0].isdigit() or keyword.iskeyword(item):
        return "Not valid"
    else:
        return "Valid"

#No5(i)
import runpy

def reverse_list(item: list):
    reversed_list = []
    indexno = len(item)
    for x in range(indexno,0, -1):
        reversed_list.append(item[x-1])
    return reversed_list


def least_spoken_langauge(item):

    data = runpy.run_path(item)
    countries = data["country_data"]

    language_count = {}
    lang = []
    lowest_lang_name = ""
    lowest_lang = []


    for country in countries:
        lang.extend(country['languages'])
        for languages in country['languages']:
            if languages in language_count:
                language_count[languages] += 1
            else:
                language_count[languages] = 1

    for x in range(20):
        lowest = 999
        for i in list(language_count):
            if language_count[i] < lowest:
                lowest = language_count[i]
                lowest_lang_name = i
            else:
                pass
        lowest_lang.append(lowest_lang_name)
        del language_count[lowest_lang_name]

    return lowest_lang


#No5(ii)
def least_populated_countries(item):

    data = runpy.run_path(item)
    countries = data["country_data"]

    lowest_population = []

    for x in range(10):
        lowest = countries[0]['population']
        lowest_population_country = countries[0]
        for country in countries:
            if country['population'] < lowest:
                lowest = country['population']
                lowest_population_country = country

        lowest_population.append(lowest_population_country['name'])
        countries.remove(lowest_population_country)

    return lowest_population

print(least_populated_countries("countries-data.py"))


