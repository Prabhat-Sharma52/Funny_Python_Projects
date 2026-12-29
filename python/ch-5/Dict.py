# #understand dictionaries in python
# #how to make dict.....
student={
    "name":"parth sharma",
    "class":"VIII",
    "Roll":"2",
    "mobno.":9837612671,
    "address":"Davkaura,post-Navinagar",
    "Gmail":"dksharma8005@gmail.com"
}
print(student,type(student))


# # Practice Question 1
# # Create a dictionary named marks to store marks of 3 subjects.
# # Add the subjects one by one and print the final dictionary.

math = 50
science = 45
Gk = 80

Marks = {
    "Math":math,
    "Science":science,
    "Gk":Gk
}
print(Marks,type(Marks))

# Some opreations in Dictionry
#1.Add or remove
dicton ={"name":"Parth","Class":8,"Age":12} 
print(dicton)
dicton["name"]= "Ramu"
print(dicton)
dicton.pop("name")
