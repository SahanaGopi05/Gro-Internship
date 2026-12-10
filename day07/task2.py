def greet(name, greeting="Hello", *, shout=False):
    message = greeting + ", " + name
    if shout:
        message = message.upper()
    return message
print(greet("Sahana"))
print(greet("Sahana", "Good morning"))
print(greet("Sahana", greeting="Welcome"))
print(greet("Sahana", greeting="Hello", shout=True))