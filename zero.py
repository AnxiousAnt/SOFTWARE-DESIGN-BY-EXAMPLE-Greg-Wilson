# Objects and Classes
# https://third-bit.com/sdxpy/oop/#oop-func-obj

# Objects
"""
Historically, object-oriented programming (OOP) was invented to solve two problems:
1. What is a natural way to represent real-world "things" in code?
2. How can we organize code to make it easier to understand, test and extend?
"""


import math

class Shape:
    def __init__(self, name):
        self.name = name
    
    def perimeter(self):
        raise NotImplementedError("perimeter")
    
    def area(self):
        raise NotImplementedError("area")

# A specification like the one above is sometimes called a contract because an object must satisfy it in order to be considered a shape.

class Square(Shape):
    def __init__(self, name, side):
        super().__init__(name)
        self.side = side
    
    def perimeter(self):
        return 4 * self.side

    def area(self):
        return self.side ** 2

class Circle(Shape):
    def __init__(self, name, radius):
        super().__init__(name)
        self.radius = radius

    def perimeter(self):
        return 2 * math.pi * self.radius

    def area(self):
        return math.pi * self.radius ** 2


# Since circles and squares have the same methods, we can use them interchangeably. This is called polymorphism, and it reduces cognitive load by allowing the people using related things to ignore their differences:

examples = [Square("sq", 3), Circle("ci", 2)]

for thing in examples:
    n = thing.name
    p = thing.perimeter()
    a = thing.area()
    print(f"{n} has perimeter {p:.2f} and area {a:.2f}")



"""
How does polymorphism work?
first thing we need to understand is that a function is an object. While the bytes in a string represent characters and the bytes in an image represent pixels, the bytes in a function are instructions. when python executes the code below, it creates an object in memory that contains the instructions to print a string and assigns that object to the variable "example":
"""

def example():
    print("in example")

# We can create an alias for the function by assigning it to another variable and then call the function by referencing that second variable. Doing this doesn’t alter or erase the connection between the function and the original name:

alias = example
alias() # will print "in example"

# We can also store function objects in data structures like lists and dictionaries. Let’s write some functions that do the same things as the methods in our original Python and store them in a dictionary to represent a square

# square
def square_perimeter(thing):
    return 4 * thing["side"]

def square_area(thing):
    return thing["side"] ** 2

def square_new(name, side):
    return {
        "name": name,
        "side": side,
        "perimeter": square_perimeter,
        "area": square_area
    }

# circle
def circle_perimeter(thing):
    return 2 * math.pi * thing["radius"]

def circle_area(thing):
    return math.pi * thing["radius"] ** 2

def circle_new(name, radius):
    return {
        "name": name,
        "radius": radius,
        "perimeter": circle_perimeter,
        "area": circle_area
    }

# If we want to use one of the “methods” in this dictionary, we call it like this:

def call(thing, method_name):
    return thing[method_name](thing)

examples = [square_new("sq", 3), circle_new("ci", 2)]
for ex in examples:
    n = ex["name"]
    p = call(ex, "perimeter")
    a = call(ex, "area")
    print(f"{n} {p:.2f} {a:.2f}")

"""
The function "call" looks up the function stored in the dictionary, then calls that function with the dictionary as its first object; in other words, instead of using obj.meth(arg) we use obj["meth"](obj, arg). Behind the scenes, this is (almost) how objects actually work. We can think of an object as a special kind of dictionary. A method is just a function that takes an object of the right kind as its first parameter (typically called self in Python).
"""

# Classes
"""
One problem with implementing objects as dictionaries is that it allows every single object to behave slightly differently. In practice, we want objects to store different values (e.g., different squares to have different sizes) but the same behaviors (e.g., all squares should have the same methods). We can implement this by storing the methods in a dictionary called Square that corresponds to a class and having each individual square contain a reference to that higher-level dictionary (Figure 2.3). In the code below, that special reference uses the key "_class":
"""

def square_perimeter(thing):
    return 4 * thing["side"]

def square_area(thing):
    return thing["side"] ** 2   

Square = {
    "perimeter": square_perimeter,
    "area": square_area,
    "_classname": "Square"
}

def square_new(name, side):
    return {
        "name": name,
        "side": side,
        "_class": Square
    }

# circle
def circle_perimeter(thing):
    return 2 * math.pi * thing["radius"]

def circle_area(thing):
    return math.pi * thing["radius"] ** 2

Circle = {
    "perimeter": circle_perimeter,
    "area": circle_area,
    "_classname": "Circle"
}

def circle_new(name, radius):
    return {
        "name": name,
        "radius": radius,
        "_class": Circle
    }


def call(thing, method_name):
    return thing["_class"][method_name](thing)

examples = [square_new("sq", 3), circle_new("ci", 2)]
for ex in examples:
    n = ex["name"]
    p = call(ex, "perimeter")
    a = call(ex, "area")
    c = ex["_class"]["_classname"]
    print(f"{n} is a {c}: {p:.2f} {a:.2f}")


"""
Arguments vs. Parameters
Many programmers use the words argument and parameter interchangeably, but to make our meaning clear, we call the values passed into a function its arguments and the names the function uses to refer to them as its parameters. Put another way, parameters are part of the definition, and arguments are given when the function is called.
"""

# Arguments

def show_args(title, *args, **kwargs):
    print(f"{title} args '{args}' and kwargs '{kwargs}'")

show_args("nothing")
show_args("one unnamed argument", 1)
show_args("one named argument", second="2")
show_args("one of each", 3, "test", "onemore", fourth="4", twelth="13")

def show_spread(left, middle, right):
    print(f"left {left} middle {middle} right {right}")

all_in_list = [1, 2, 3]
show_spread(*all_in_list)

all_in_dict = {"right": 30, "left": 10, "middle": 20}
show_spread(**all_in_dict)

# With these tools in hand, let’s add a method to our Square class to tell us whether a square is larger than a user-specified size:

def square_perimeter(thing):
    return 4 * thing["side"]

def square_area(thing):
    return thing["side"] ** 2   

def square_larger(thing, size):
    return call(thing, "area") > size

Square = {
    "perimeter": square_perimeter,
    "area": square_area,
    "larger": square_larger,
    "_classname": "Square"
}

def square_new(name, side):
    return {
        "name": name,
        "side": side,
        "_class": Square
    }

# circle
def circle_perimeter(thing):
    return 2 * math.pi * thing["radius"]

def circle_area(thing):
    return math.pi * thing["radius"] ** 2

def circle_larger(thing, size):
    return call(thing, "area") > size

Circle = {
    "perimeter": circle_perimeter,
    "area": circle_area,
    "larger": square_larger,
    "_classname": "Circle"
}

def circle_new(name, radius):
    return {
        "name": name,
        "radius": radius,
        "_class": Circle,
        "test": 1
    }


def call(thing, method_name, *args):
    return thing["_class"][method_name](thing, *args)

examples = [square_new("sq", 3), circle_new("ci", 2)]
for ex in examples:
    n = ex["name"]
    p = call(ex, "perimeter")
    a = call(ex, "area")
    c = ex["_class"]["_classname"]
    print(f"{n} is a {c}: {p:.2f} {a:.2f}")
    result = call(ex, "larger", 10)
    print(f"is {ex['name']} larger? {result}")

# However, we now have two functions that do exactly the same thing—the only difference between them is their names. Anything in a program that is duplicated in several places will eventually be wrong in at least one, so we need to find some way to share this code.

# Inheritance


# The tool we want is inheritance. To see how this works in Python, let’s add a method called density to our original Shape class that uses other methods defined by the class
class Shape:
    def __init__(self, name):
        self.name = name
    
    def perimeter(self):
        raise NotImplementedError("perimeter")
    
    def area(self):
        raise NotImplementedError("area")
    
    def density(self, weight):
        return weight / self.area()


class Square(Shape):
    def __init__(self, name, side):
        super().__init__(name)
        self.side = side
    
    def perimeter(self):
        return 4 * self.side

    def area(self):
        return self.side ** 2

class Circle(Shape):
    def __init__(self, name, radius):
        super().__init__(name)
        self.radius = radius

    def perimeter(self):
        return 2 * math.pi * self.radius

    def area(self):
        return math.pi * self.radius ** 2

examples = [Square("sq", 3), Circle("ci", 2)]
for ex in examples:
    n = ex.name
    d = ex.density(5)
    print(f"{n}: {d:.2f}")


# To enable our dictionary-based “classes” to do the same thing, we create a dictionary to represent a generic shape and give it a “method” to calculate density:

def shape_density(thing, weight):
    return weight / call(thing, "area")

Shape = {
    "density": shape_density,
    "_classname": "Shape",
    "_parent": None
}


def square_perimeter(thing):
    return 4 * thing["side"]

def square_area(thing):
    return thing["side"] ** 2   

def square_larger(thing, size):
    return call(thing, "area") > size

def square_color(thing):
    return "red"

Square = {
    "perimeter": square_perimeter,
    "area": square_area,
    "larger": square_larger,
    "color": square_color,
    "_classname": "Square",
    "_parent": Shape
}

def square_new(name, side):
    return {
        "name": name,
        "side": side,
        "_class": Square
    }

# circle
def circle_perimeter(thing):
    return 2 * math.pi * thing["radius"]

def circle_area(thing):
    return math.pi * thing["radius"] ** 2

def circle_larger(thing, size):
    return call(thing, "area") > size

def circle_color(thing):
    return "blue"

Circle = {
    "perimeter": circle_perimeter,
    "area": circle_area,
    "larger": circle_larger,
    "color": circle_color,
    "_classname": "Circle",
    "_parent": Shape
}


def circle_new(name, radius):
    return {
        "name": name,
        "radius": radius,
        "_class": Circle,
    }


def call(thing, method_name, *args):
    method = find(thing["_class"], method_name)
    return method(thing, *args)

def find(cls, method_name):
    while cls is not None:
        if method_name in cls:
            return cls[method_name]
        cls = cls["_parent"]
    raise NotImplementedError(method_name)

examples = [square_new("sq", 3), circle_new("ci", 2)]
for ex in examples:
    n = ex["name"]
    p = call(ex, "perimeter")
    a = call(ex, "area")
    c = ex["_class"]["_classname"]
    print(f"{n} is a {c}: {p:.2f} {a:.2f}")
    result = call(ex, "larger", 10)
    print(f"is {ex['name']} larger? {result}")
    d = call(ex, "density", 5)
    print(f"{n}'s density is {d:.2f}")
    print(call(ex, "color"))


# We do have one task left, though: we need to make sure that when a square or circle is made, it is made correctly. In short, we need to implement constructors. We do this by giving the dictionaries that implement classes a special key _new whose value is the function that builds something of that type:

def shape_density(thing, weight):
    return weight / call(thing, "area")

def shape_new(name):
    return {
        "name": name,
        "_class": Shape
    }

Shape = {
    "density": shape_density,
    "_classname": "Shape",
    "_parent": None,
    "_new": shape_new
}

def make(cls, *args):
    return cls["_new"](*args)

def square_perimeter(thing):
    return 4 * thing["side"]

def square_area(thing):
    return thing["side"] ** 2   

def square_larger(thing, size):
    return call(thing, "area") > size

def square_color(thing):
    return "red"

def square_new(name, side):
    return make(Shape, name) | {
        "side": side,
        "_class": Square
    }

Square = {
    "perimeter": square_perimeter,
    "area": square_area,
    "larger": square_larger,
    "color": square_color,
    "_classname": "Square",
    "_parent": Shape,
    "_new": square_new
}

# circle
def circle_perimeter(thing):
    return 2 * math.pi * thing["radius"]

def circle_area(thing):
    return math.pi * thing["radius"] ** 2

def circle_larger(thing, size):
    return call(thing, "area") > size

def circle_color(thing):
    return "blue"

Circle = {
    "perimeter": circle_perimeter,
    "area": circle_area,
    "larger": circle_larger,
    "color": circle_color,
    "_classname": "Circle",
    "_parent": Shape, 
    "_new": circle_new
}


def circle_new(name, radius):
    return make(Shape, name) | {
        "radius": radius,
        "_class": Circle,
    }


def call(thing, method_name, *args):
    method = find(thing["_class"], method_name)
    return method(thing, *args)

def find(cls, method_name):
    while cls is not None:
        if method_name in cls:
            return cls[method_name]
        cls = cls["_parent"]
    raise NotImplementedError(method_name)

examples = [make(Square, "sq", 3), make(Circle, "ci", 2)]
for ex in examples:
    
    n = ex["name"]
    p = call(ex, "perimeter")
    a = call(ex, "area")
    c = ex["_class"]["_classname"]
    print(f"{n} is a {c}: {p:.2f} {a:.2f}")
    result = call(ex, "larger", 10)
    print(f"is {ex['name']} larger? {result}")
    d = call(ex, "density", 5)
    print(f"{n}'s density is {d:.2f}")
    print(call(ex, "color"))
    print(" implementation of classes, objects using dictionaries complete with constructors")
