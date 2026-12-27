
def log_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Funktion: {func.__name__}")
        print(f"Argument: {args}")
        return func(*args, **kwargs)
    return wrapper


@log_decorator
def addera(a, b):
    return a + b


resultat = addera(3, 5)
print(f"Resultat: {resultat}")


