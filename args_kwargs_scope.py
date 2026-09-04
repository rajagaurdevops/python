# ============================================================
# Python *args and **kwargs
# ============================================================
#
# Sometimes we do not know how many arguments will be passed
# to a function.
#
# *args  -> accepts any number of positional arguments
#           and stores them as a tuple.
#
# **kwargs -> accepts any number of keyword arguments
#             and stores them as a dictionary.

# ============================================================
# 1. Using *args to Accept Any Number of Arguments
# ============================================================

def my_function(*kids):
    print("The youngest child is " + kids[2])

my_function("Emil", "Tobias", "Linus")

# ============================================================
# 2. What is *args?
# ============================================================
#
# *args allows a function to accept any number of
# positional arguments.
#
# Inside the function, args becomes a tuple.
# ============================================================

def my_function(*args):
    print("Type:", type(args))
    print("First argument:", args[0])
    print("Second argument:", args[1])
    print("All arguments:", args)


my_function("Emil", "Tobias", "Linus")

# ============================================================
# 3. Using *args with Regular Arguments
# ============================================================
#
# Regular parameters must come before *args.
# ============================================================

def my_function(greeting, *names):
    for name in names:
        print(greeting, name)


my_function("Hello", "Emil", "Tobias", "Linus")

# "Hello" -> greeting
# "Emil", "Tobias", "Linus" -> names tuple

# ============================================================
# 4. Practical Example: Sum Using *args
# ============================================================
#
# We can use *args when we want to accept any number
# of numbers.
# ============================================================

def sum_numbers(*numbers):
    total = 0
    for num in numbers:
        total += num

    return total

print(sum_numbers(1, 2, 3))
print(sum_numbers(10, 20, 30, 40))
print(sum_numbers(5))

# ============================================================
# 5. Finding the Maximum Value Using *args
# ============================================================

def find_max(*numbers):
    # If no arguments are passed
    if len(numbers) == 0:
        return None
    max_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num

print(find_max(3, 7, 2, 9, 1))

# ============================================================
# 6. What is **kwargs?
# ============================================================
#
# **kwargs allows a function to accept any number of
# keyword arguments.
#
# Inside the function, kwargs becomes a dictionary.
# ============================================================

def my_function(**kid):
    print("His last name is " + kid["lname"])

my_function(fname="Tobias", lname="Refsnes")

# ============================================================
# 7. Accessing Values from **kwargs
# ============================================================

def show_info(**myvar):
    print("Type:", type(myvar))
    print("Name:", myvar["name"])
    print("Age:", myvar["age"])
    print("All data:", myvar)

show_info(
    name="Tobias",
    age=30,
    city="Bergen"
)

# ============================================================
# 8. Using **kwargs with Regular Arguments
# ============================================================
#
# Regular parameters must come before **kwargs.
# ============================================================

def user_info(username, **details):

    print("Username:", username)
    print("Additional details:")

    for key, value in details.items():
        print(" ", key + ":", value)

user_info(
    "emil123",
    age=25,
    city="Oslo",
    hobby="coding"
)

# ============================================================
# 9. Combining *args and **kwargs
# ============================================================
#
# You can use regular parameters, *args and **kwargs
# in the same function.
#
# The order must be:
#
# 1. Regular parameters
# 2. *args
# 3. **kwargs
# ============================================================

def my_function(title, *args, **kwargs):

    print("Title:", title)
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)

my_function(
    "User Info",
    "Emil",
    "Tobias",
    age=25,
    city="Oslo"
)

# ============================================================
# 10. Unpacking Arguments with *
# ============================================================
#
# The * operator can also be used when CALLING a function.
#
# It can unpack a list/tuple into separate positional arguments.
# ============================================================

def add_numbers(a, b, c):
    return a + b + c

numbers = [1, 2, 3]
result = add_numbers(*numbers)
print(result)

# ============================================================
# 11. Unpacking Dictionary with **
# ============================================================
#
# The ** operator can unpack a dictionary into
# keyword arguments.
# ============================================================

def greet(fname, lname):
    print("Hello", fname, lname)
person = {
    "fname": "Emil",
    "lname": "Refsnes"
}
greet(**person)



# Challenge 2: Multiple Return Values
def get_min_max(numbers):
    """Returns a tuple containing (min_value, max_value)."""
    minimum = min(numbers)
    maximum = max(numbers)
    return minimum, maximum

min_val, max_val = get_min_max([3, 7, 2, 9, 1])
print(f"Challenge 2 Output: Minimum = {min_val}, Maximum = {max_val}")


# Challenge 6: Variable-Length Keyword Arguments (**kwargs)
def build_profile(name, **user_info):
    """Accepts arbitrary key-value pairs as a dictionary."""
    print(f"\nChallenge 6 Output: Profile for {name}:")
    for key, value in user_info.items():
        print(f"  {key.capitalize()}: {value}")

build_profile(name="Raja", role="DevOps Engineer", location="India", experience="2 years")


# Challenge 3: Default Parameter Values
def create_user(username, role="Viewer", is_active=True):
    """Demonstrates default parameter values."""
    print(f"User: {username} | Role: {role} | Active: {is_active}")

print("\n--- Challenge 3 Output ---")
create_user("alice")
create_user("bob", role="Admin", is_active=False)