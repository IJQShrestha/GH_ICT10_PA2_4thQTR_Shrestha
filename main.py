#Object-Oriented Programming
#Object-Oriented Programming
from pyscript import display, document

class Dog:
    def __init__(self, name, age, color, breed):
        self.name = name
        self.age = age
        self.color = color
        self.breed = breed

    def bark(self):
        display('bark'*3, target='output5')    # create a method


dog1 = Dog('Luna', 1, 'black', 'German Shepherd')
dog2 = Dog('Ollie', 7, 'white', 'Maltese Shh tzu')
    
def create_dog(e):
    class Dog3(Dog):
        pass

    name = document.getElementById('name').value
    age = document.getElementById('age').value
    color = document.getElementById('color').value
    breed = document.getElementById('breed').value

    dog3 = Dog3(name, age, color, breed)
    display(f'{name} is a {age} year old. It is {color} and a {breed}', target='output5')
# get the value from a form 
# repositiory link: GH_ICT10_PA2_4thQTR_lastname
# submit the repository linn knk in the vn