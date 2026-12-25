# def divide(a,b):
#      try:
#          print("program is starting")
#          result = a/b
#          print("the result is ",result)
#
#      except ZeroDivisionError:
#          print("you can not divide by zero")
#          print("program is finished")
#
# divide(10,4)
# divide(5,0)
#
#
#
#
#
#
# def readposint():
#      while True:
#          text = input("enter a positive integer: ")
#          try:
#              n = int(text)
#              if n > 0:
#                  return n
#              else:
#                  print(n,"is not a positive integer")
#          except ValueError:
#              print("is not a integer")
#
# number = readposint()
# print("the number you entered is ",number)
#
#
#
#
#
#
#
#
#
#
# def calculate(text):
#      parts = text.split()
#      if len(parts) != 3:
#          return "Hatalı ifade"
#      op = parts[1]
#      try:
#          a = float(parts[0])
#          b = float(parts[2])
#          if op == "+":
#              result = a + b
#          elif op == "-":
#              result = a - b
#          elif op == "*":
#              result = a * b
#          elif op == "/":
#              result = a / b
#          else:
#              return "Bilinmeyen işlem"
#      except ValueError:
#          return "Not a number"
#      except ZeroDivisionError:
#          return "You can't divide by zero"
#      return result
# while True:
#      text = input("Operation(to quit press q))")
#      if text == "q":
#          break
#      print(calculate(text))
#


#
# def process(data,index):
#     try:
#         value = data[index]
#         result = 100/value
#     except IndexError:
#         print("index out of range")
#
#     except ZeroDivisionError:
#         print("you cant divide by zero")
#
#     else:
#         print("Result" , result)
#
#     finally:
#         print("the process is done")
#
# nums = [4,0,5]
# process(nums,0)
# process(nums,1)
# process(nums,7)


prices = {"elma": 10, "muz": 15, "armut": 20}
cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}

# def totalCost(prices,cart):
#      total = 0
#
#      for item in cart:
#          try:
#              quantity = int(cart[item])
#              price = prices[item]
#              total = total + quantity * price
#          except ValueError:
#              print(item,"Invalid cart item")
#          except KeyError:
#              print(item,"the key is not found")
#      return total
# print("total cost ", totalCost(prices,cart))
