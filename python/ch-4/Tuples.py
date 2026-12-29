#we are reading tuples in this chapter
#how to make tuples 
tuple = (1,2,3,4,5,6,7,8,9,0)
strtuple = ("Apple","Mango","Papaya")
print(tuple)
print(strtuple)
#MAke empty or single tuple
Singletuple = (1,)
Emptytuple  = ()
print(Singletuple)
print(Emptytuple,type(Emptytuple))
##functions
print(tuple.count(5))
print(tuple.index(8)) 
print(len(tuple))
# Practice Assignment
# 1. Ask the user for their 3 favorite movies and store them in a list.
# 2. Create a tuple of marks (87, 64, 33, 95, 76) and print the highest and
# lowest marks using max() and min().
# # 3. Write a program to check grade based on marks (A/B/C/D) using if-elif-else.
# #1
# movie1 = input("Enter your first favurite movie name : ")
# movie2 = input("Enter your second favurite movie name : ")
# movie3 = input("Enter your third favurite movie name : ")
# list = [movie1,movie2,movie3]
# print(f"Here is the list of your favurite Movies {list} " "Thank you")
#2
mark = (87, 64, 33, 95, 76)
print(min(mark))
print(max(mark))
#3
marks = (87, 64, 33, 95, 76)
for mark in mark:
 if marks>=90:
    print("your grade is A")
 elif (marks >= 80):
    print("your grade is B")    
 elif (marks >= 70 ):
    print("your grade is C")
 else:(marks >=60)
 print("your grade is D")


