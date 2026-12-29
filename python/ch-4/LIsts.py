#in this chapter we learn about lists
List = [1,2,3,4,5,6,7,8,9,0]
print(List,type(List))
#Strings in list
Strlist = ["a","b","c","d"]
print(Strlist , type(Strlist))
#length of a list
print(len(List))
#indxing
print(List[0])
print(List[-1])
#Lists are mutable
List[-1]=10
print(List)
#Slicing in list
print(List[0:6])
#Maximum and minimum in list
print(max(List))
print(min(List))
l = [1,2,3,4,6,5,78]
p = []
p.append(l)
print(p,type(p))
