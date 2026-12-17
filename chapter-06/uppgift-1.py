class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Person(name='{self.name}', age={self.age})"
    
while True:
    name = input("Ange namn: ")
    age_input = input("Ange ålder: ")

    try:
        age = int(age_input)
        person = Person(name, age)
        print(person)
        break
         
    except ValueError:
        print("Åldern måste vara ett heltal. Försök igen.")
             
  