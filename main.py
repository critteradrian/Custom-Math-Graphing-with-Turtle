import math
import turtle

## getting function user wants to graph
print(
    "draw a math function (in python syntax, e.g. x**2 or 2*x)"
    )

print(
  "- logarithms must be typed in as 'log(x, base)' where the base is a number value (or e). however, the default value for the base is e if not given an input for it"
)

print(
  "- π must be typed in as 'pi' "
)

print(
  "- trigonometric functions are supported!"
)

print(
  "note: if your input has a typo, you will get warning messages and your function won't be drawn"
)

print()

user_input = input(
  "enter here: "
)

## getting color of pen
user_color = input(
  "now type in your favorite color: "
)

## setting up turtle screen
def setup_graph():
  screen = turtle.Screen()
  screen.bgcolor("white")
  screen.title("turtle custom math graph")

  t = turtle.Turtle()
  t.speed(0)
  t.penup()
  t.turtlesize(0.5, 0.5)
  t.shape("turtle")


  t.goto(-250, 0)
  t.pendown()
  t.goto(250, 0)
  t.penup()
  t.goto(0, -250)
  t.pendown()
  t.goto(0, 250)
  t.penup()

  return t

def plot_function(t, func_str, color, scale=20):
  t.color(color)
  first_point = True
  
  for x_val in range(-250, 251):
    x = x_val / scale
    
    try:

    ## getting all function info from math module
      
      function_dict = {
        "x": x,
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "sqrt": math.sqrt,
        "cbrt": math.cbrt,
        "log": math.log,
        "pi": math.pi,
        "e": math.e,
        "abs": abs,
        "cosh": math.acosh,
        "sinh": math.asinh,
        "tanh": math.atanh,
        "arccos": math.acos,
        "arcsin": math.asin,
        "arctan": math.atan,
      }

      ## evaluate input function and return calculated result of it as y value
      
      y = eval(func_str, {"__builtins__": None}, function_dict)
      screen_x = x_val
      screen_y = y*scale
      

      ## check if pos or neg infinity to prevent error

      if not math.isnan(screen_y) and not math.isinf(screen_y):
        
        ## drawing function
        ## + checking special case for abs value
        
        if abs(screen_y) <= 250:
          if first_point:
            t.goto(screen_x, screen_y)
            t.pendown()
            first_point = False
          else:
            t.goto(screen_x, screen_y)
        else:
          t.penup()
          first_point = True

## why a function won't draw as it should (incase of error)
    
    except Exception as error:
      print(f"did not draw x={x:.2f} due to: {error}")
      t.penup()
      first_point = True


## go, my function!
t = setup_graph()
print()
print("drawing!")

plot_function(t, user_input, user_color, scale=20)

print()
print("done!")
print("- if your function wasn't drawn at certain points, you should have gotten domain/complex number errors.")
print("- you may stop the program by clicking on the screen")

turtle.exitonclick()
          
