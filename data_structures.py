#list- mutable, can have duplicate data
fruits=['apple','banana','strawberry']
print("original list: " ,fruits)
fruits.append("orange")
print("new list: ",fruits) #the new value is added at the end of the list 
#to change value on a particular index
fruits[1]="grapes" #this replaces
print(fruits)
fruits.insert(1,'banana') #this adds a value and the previous value is shifted to the next index
print(fruits)
fruits.remove("banana")
print(fruits)
fruits=fruits[1:4] #prints from index 1 to n-1
print(fruits)

#tuple- immutable, koi operations nahi ho sakte
ans= (1,2,3,4,5,6)
print(ans[1]) #prints element at first index

#dictionary- stores data in key value pairs
student= {"name":"Mahek", "age": 19, "course": "cse"}
print(student["name"])
student["age"]= 30
student["course"]="designing"
print(student)
student["Age"]=50 #python is a case sensitive language so now this variable will be appended in the  dictionary
print(student)

#sets- unordered collection of data, no duplicates allowed
numbers={1,1,1,2,2,3,4,4,5,2,8,1,2,9}
print(numbers) 
numbers.add(11) #adds a number at the end of the set
print(numbers) 
numbers.remove(8)
print(numbers)
templist=list(numbers) #ye hamare set ko list main convert kar dega 
templist.pop(2) #index 2 pe jo element hai vo remove ho jayega 

#JUMP STATEMENTS
#break
for number in range(1,11):
    if(number==3):
        break; #jo number diya hai vaha tak hi iteration chalega aage ka nahi print hoga
    print(number)

#contine
for k in range(1,11):
    if(k==3):
        continue; #jo number diya hai if statement main vo skip ho jayega but aage ka print hoga
    print(k)

#pass
for m in range(1,11):
    if(m==3):
        pass #agar humko uss point pe condition nahi pata hai to pass use karo abhi code main kuch change nahi hoga vo vaise hi execute hoga, ye bas isliye hai ki block empty rahega to error aayegi
    print(m)

