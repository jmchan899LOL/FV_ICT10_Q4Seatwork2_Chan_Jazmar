
from pyscript import document, display

class Classmate:
    def __init__(self, name, section, subject):  #reads the categories of each classmate
        self.name=name
        self.section=section
        self.subject=subject

    def introduce(self):
        return "Hi! I am " + self.name + " from " + self.section + ". My favorite subject is " + self.subject + "." #returns the introduction of each classmate when the "Show List" button is clicked

c1 = Classmate("Miko Bernardo", "Grade 10", "Math")
c2 = Classmate("Carriena Caguiron", "Grade 10", "English")
c3 = Classmate("Lorenzo Calida", "Grade 10", "Math")
c4 = Classmate("Jazmar Chan", "Grade 10", "Social Studies")
c5 = Classmate("Michael Balagat", "Grade 10", "Science")

classmates = [c1, c2, c3, c4, c5]

classmates = [c1, c2, c3, c4, c5]  #list of classmates


def add(event):
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    subject = document.getElementById("subject").value

    c = Classmate(name, section, subject)


    classmates.append(c)

    document.getElementById("output").innerHTML = "Classmate added!"  #shows "Classmate added!" when it adds a classmate


def show(event):
    text = ""

    for c in classmates:
        text += c.introduce() + "<br>"  

    document.getElementById("output").innerHTML = text #shows the list of classmates with their introductions when the "Show List" button is clicked