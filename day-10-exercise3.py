"""
#No1
file = open("countries.py", "r")

content = file.readlines()

for i in range(1,len(content)):
    if "land" in content[i]:
        print(content[i].strip())
    else:
        pass


#No2
fruit = ['banana', 'orange', 'mango', 'lemon'] 
lengtharray  = len(fruit)
reversefruit = []

for i in range(0, lengtharray):
    reversefruit.append(fruit[(lengtharray-1)-i])

print(reversefruit)
"""

#No3
import runpy
data = runpy.run_path("countries-data.py")
countries = data["country_data"]

language_count = {}
lang = []

for country in countries:
    lang.extend(country['languages'])
    for languages in country['languages']:
        if languages in language_count:
            language_count[languages] += 1
        else:
            language_count[languages] = 1

languages_unique = set(lang)

print(languages_unique)
print(f"number of languages: {len(languages_unique)}")


highest = 0
highest_lang = []
highest_lang_name = ""

for x in range(10):
    highest = 0
    added = False
    for i in list(language_count):
        if not added:    
            if language_count[i] > highest:
                highest = language_count[i]
                highest_lang_name = i
                added = True
            else:
                pass 
    highest_lang.append(highest_lang_name)
    del language_count[highest_lang_name]
print(language_count)
print("")
print(highest_lang)
