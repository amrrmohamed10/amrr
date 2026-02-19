


### Q1

#Write a program that:
#* Takes the user's **name** and **age**
#* Prints a message like:
#Hello Ahmed, you are 21 years old


1
nam=input("enter your name")
age=input("enter your age")
print("hello" ,nam,"you are ",age,"years old")





2

#Write a program to:

#* Take two numbers from the user
#* Print:
#  #* Sum
  #* Difference
 # * Multiplication
#* Division
2
num1 = int(input("enter num1"))
num2 = int(input("enter num2"))
print(num1+num2)
print(num1-num2)
print(num1*num2)
print(num1/num2)

 #Q3

#Create variables of the following types:

#* int
#* float
#* string
#* boolean

#Print each variable with its data type using `type()`.



3

a=10
f=0.4
b=True
s="amr"
print(a,type(a))
print(f,type(f))
print(b,type(b))
print(s,type(s))


 #Q4

#Ask the user to enter a value, then:

#* Print its data type
#* Try converting it to **int** and **float**

4
value = input("Enter value: ")
print(value, type(value))
value_int = int(value)
print(value_int , type(value_int))
value_float =(float(value))
print(value_float,type(value_float))

#Q5
#text = "python programming"
#Do the following:
#* Print the first character
#* Print the last character
#* Print the length of the string
#* Convert the string to uppercase
#* Replace `"python"` with `"java"`


5

text= "python programming"
print(len(text))
print(text.upper())
print(text[-1:18:18])
print(text[0:18:18])
print(text.replace("python","java"))



# Q6
#Ask the user to enter a string, then:
#* Print the first and last character
#* Check if the string contains the word `"python"`


6

user=input("enter a string" )
if "python" in user:
  print("user contain python")
else:  
 print("user does not contain python")




#Q7

#word = "programming"
#Print:
#* `"program"`
#* `"ming"`
#* The string reversed

7
word="programming"
print(word[0:7])
print(word[7:])


#Q8

#Ask the user to enter a string, then:

#* Print the string without the first and last characters

8
ask = input("ask the user to enter a string")
print(ask[1:-1])

### Q9

#Create a list of 5 numbers:
#* Print the list
#* Print the max and min values
#* Add a new number to the list
#* Remove the last element


9

num_list=[1,2,3,4,5]
print(num_list)
num_list.pop()
print(num_list)
num_list.append(6)
print(num_list)
print(max(num_list), min(num_list))



#Q10
#```python
#numbers = [10, 20, 30, 40, 50]
#Do the following:
#* Change `30` to `35`
#* Print the list in reverse order

10

numbers=[10,20,30,40,50]
print(numbers)
numbers[2]=35
print(numbers)
numbers.reverse()
print(numbers)

#Q11
#Create a tuple of 4 fruits:
#* Print the tuple
#* Print the second element
#* Try to change one element and write a comment explaining what happens


11

my_tuple=("mango","apple","kiwi","peach")
print(my_tuple)
print(my_tuple[1])
my_tuple[0]="watermelon"


#Q12

#tuples [immutable]can not be change after create
#Convert the tuple to a list, then:
#* Add a new fruit
#* Convert it back to a tuple




12

my_tuple=("mango","apple","kiwi","peach")
print(my_tuple)
print(my_tuple[1])
my_list=list(my_tuple)
print(my_list , type(my_list))
my_list.append("watermelon")
print(my_list)
my_tuple=tuple(my_list)
print(my_tuple , type(my_tuple))




#Q13
#Create a set with duplicated values:
#```python
#nums = {1, 2, 3, 3, 4, 5}
#* Print the set
#* Explain what happened in a comment


13

nums={1,2,3,4,3,5}
print(nums)
#we have two 3 but in the output will sho only one because in the sets they doesnt allow to be duplicated




#⭐ Bonus (Optional)
### Q14
#Ask the user to enter a sentence, then:
#* Print the number of characters
#* Print the number of words
#* Print the sentence reversed


ask_user=input("ask the user to enter a sentence")
print(len(ask_user))
words=ask_user.split()
print(len(words))
sentence=reversed(ask_user)
print(sentence)
