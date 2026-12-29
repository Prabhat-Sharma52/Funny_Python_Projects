#basics of for loop

num = ["ram","shyam","Krishna"]
for i in num:
    print( "saumya like",i)


#ranges in loop
#range(start,stop,step)
for i in range(1,10,1):
    print(i)
#another example
for i in range(21): #if start and step not written ut has an deafult value is 1 but stop is necessary
    print(i)

#continue
items = [1, 2, 3, 4]
for i in items:
    if i == 2:
        continue
    print(i)
  
#Break
item = [1,2,3,4,5,6]
for i in item:
    if i == 2:
        break
    print(i)



   

 