# def combine_lists(list1, list2):
#     combined = list1 + list2
#     print(combined)
#
# a = [1,2,3,4]
# b = ["red","yellow","green","blue"]
# combine_lists(a,b)











# def print_common_elements(list1,list2):
#     for i in list1:
#         for i in list2:
#             print(i)
#
#
# a = [1,2,3,4,5]
# b = [4,5,6,7,8,9]
# print_common_elements(a,b)










# def check_palindrome(a_list):
#     reversed_list = []
#     for element in a_list:
#         reversed_list.insert(0,element)
#     if a_list == reversed_list:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
#
# a = [1,2,3,2,1]
# b = [4,5,6]
#
# check_palindrome(a)
# check_palindrome(b)







#
# def second_largest(arr):
#     largest = max(arr)
#     second = None
#     for elem in arr:
#         if elem  != largest:
#             if second == None or elem > second:
#                 second = elem
#     return second
# a = [10,2,3,4,5]
#
# print(second_largest(a))





#
# def ilter_range(lst):
#     result = []
#     for i in lst:
#         if 10 <= i < 50:
#             result.append(i)
#     return result
# a = [5,10,25,50,51,33,8]
# print(ilter_range(a))


#
# #sınav soru 1
# def interleaveStrings(s1,s2):
#     result =""
#     for i in range(len(s1)):
#         result += s1[i] + s2[i]
#     return result
# print(interleaveStrings("abc","def"))


# soru 2
# def factorial(n):
#     result = 1
#     for i in range(2,n + 1):
#         result *= i
#     return result
#
#
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total += factorial(int(digit))
#     return total == n
# print(isStrong(145))




# soru 3

# passed = 0
# failed = 0
# total = 0
# count = 0
# score = int(input("Enter score: "))
# while score != -1:
#     if score >= 60:
#         passed = passed + 1
#     else:
#         failed = failed + 1
#     total = total + score
#     count = count + 1
#     score = int(input("Enter score: "))
#
# print("Passed: " + str(passed))
# print("Failed: " + str(failed))
# if count > total:
#     print("no scores entered")
# else:
#     print("Score: " + total / count)