# def fizz_buzz(num):
#
#      for i in range(1,num+1):
#          if i % 3 == 0:
#              print('Fizz')
#          elif i % 5 == 0:
#              print('Buzz')
#          elif i % 15 == 0:
#              print('FizzBuzz')
#          else:
#              print(i)
#
# fizz_buzz(16)
import turtle


# def digit_sum(n):
#     total = 0
#     while n > 0:
#         total += n % 10
#         n //= 10
#     return total
# print(digit_sum(1234))


# def alternate_case(s):
#     result = ''
#     for i in range(len(s)):
#         if i % 2 == 0:
#             result = result + s[i].upper()
#         else:
#             result = result + s[i].lower()
#     return result
#
# print(alternate_case('hello world'))

#
# import turtle
# t = turtle.Turtle()
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# t.pensize(3)
# colors = ["red", "yellow","blue"]
#
# def draw_polygon(t,sides,lenght):
#     for i in range(sides):
#        t.forward(lenght)
#        t.left(360/sides)
#
# for i in range(3):
#     t.penup()
#     t.goto(-150 + i*120,-30)
#     t.pendown()
#     t.color(colors[i])
#
#     draw_polygon(t,i + 3,60)
#
# wn.exitonclick()
#
#
# def filled_square(t, size, color):
#     t.fillcolor(color)
#     t.begin_fill()
#
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#     t.end_fill()
#
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# t = turtle.Turtle()
#
# for i in range(5):
#     t.penup()
#     t.goto(-165 + i * 70 , -25)
#     t.pendown()
#     if i  %  2 == 0:
#         filled_square(t, 50, "red")
#
#     else:
#         filled_square(t, 50, "blue")
# wn.exitonclick()
# import turtle
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# t = turtle.Turtle()
# t.pensize(2)
# t.speed(89)
#
# def draw_square(t, size):
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#
# for i in range(12):
#     draw_square(t, 80)
#     t.left(30)
#
# wn.exitonclick()




# import turtle
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# t = turtle.Turtle()
# t.speed(900)
# def draw_square(t,size,filled):
#     if filled:
#         t.begin_fill()
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#     if filled:
#         t.end_fill()
#
# size = 40
# for row in range(6):
#     for col in range(6):
#         t.penup()
#         t.goto(-120 + col*size,-120 + row*size)
#         t.pendown()
#         draw_square(t,size,(row + col) % 2 == 0)
#         t.penup()

#wn.exitonclick()





























