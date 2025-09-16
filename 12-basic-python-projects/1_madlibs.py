
youtuber = "some string"

print("Suscríbite a "+ youtuber)
print("Suscríbite a {}".format(youtuber))
print(f"Suscribete a {youtuber}")

adj = input("Adjective: ")
verb1 = input("Verb: ")
verb2 = input("Verb: ")
famous_person = input("Famous person:   ")


madlib = f"Computer programming is so {adj}! It make so excited all the time because \
    i love to {verb1}. Stay hydrated and {verb2} like you are {famous_person}"

print(madlib)

def madlib_generator():
    """Generates a fun madlib story about programming by collecting user input."""
    adj = input("Enter an adjective: ")
    verb1 = input("Enter first verb: ")
    verb2 = input("Enter second verb: ")
    famous_person = input("Enter a famous person's name: ")
    
    madlib = f"Computer programming is so {adj}! It makes me excited all the time because \
I love to {verb1}. Stay hydrated and {verb2} like you are {famous_person}!"

    print("\nYour madlib story:")
    print(madlib)
    return madlib

madlib_generator()