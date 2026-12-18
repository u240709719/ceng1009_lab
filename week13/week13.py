# def letterTable(text):
#     alphabet = "abcdefghijklmnopqrstuvwxyz"
#     count = {}
#     for ch in text.lower():
#         if ch in alphabet:
#             if ch in count:
#                 count[ch] += 1
#             else:
#                 count[ch] = 1
#     for letter in sorted(count):
#         print(letter, count[letter])
#
#
# sentence = input("Enter a sentence: ")
# letterTable(sentence)











# def add_fruit(inventory, fruit, quantity=0):
#     if fruit in inventory:
#         inventory[fruit] += quantity
#     else:
#         inventory[fruit] = quantity
#
#
# new_inventory = {}
# add_fruit(new_inventory, 'strawberries', 10)
# print('strawberries' in new_inventory)
# print(new_inventory['strawberries'])
# add_fruit(new_inventory, 'strawberries', 25)
# print(new_inventory['strawberries'])
# add_fruit(new_inventory, 'bananas')
# print(new_inventory['bananas'])



#
# def translator(sentence):
#
#     pirate = {
#         "sir" : "matey",
#         "hotel" :"fleabag inn",
#         "student" : "swabbie" ,
#         "boy" : "matey",
#         "madam": "proud beauty",
#         "professor": "foulblaggart",
#         "hello" :"avast",
#         "students": "swabbies"
#     }
#     result = []
#     for word in sentence.split():
#         if word in pirate:
#             result.append(pirate[word])
#         else:
#             result.append(word)
#
#     return " ".join(result)
# print(translator("hello there students gönül"))






# grades = {"Ayşe": [85, 92, 78], "Mehmet": [55, 61, 48],
#  "Zeynep": [90, 88, 95], "Can": [70, 65, 80]}
#
#
#
# def avarage (scores):
#     total = 0
#     for score in scores:
#         total += score
#
#     return total / len(scores)
#
# def getGrades (marks):
#     if marks >= 90:
#         return "A"
#     elif marks >= 80:
#         return "B"
#     elif marks >= 70:
#         return "C"
#     elif marks >= 60:
#         return "D"
#     else:
#         return "E"
#
#
# def reportGrades(grades):
#     for name in grades:
#         avg = avarage(grades[name])
#         print(name, round(avg, 1) , getGrades(avg))
#
#
#
#
#
# def topStudents (scores):
#     best = None
#     for name in scores:
#         if best is None or avarage(scores[name]) > avarage(best):
#             best = name
#         return best
#
# reportGrades(grades)
# print("en yüksek ortalama",topStudents(grades))
#