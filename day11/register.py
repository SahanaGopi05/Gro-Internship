routes = {}
def register(func):
    routes[func.__name__] = func
    return func

@register
def home():
    print("Welcome to Home Page")

@register
def about():
    print("About Page")

routes["home"]()
routes["about"]()