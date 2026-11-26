'''DAY 2 — DATA TYPES, COMPARISONS, AND SEQUENCES

Topic 1 — Data Types and type()

1. Display the Python type of each value: 25, 25.0, the text "25",
   and the Boolean value True.
code:
-----'''
print(type(a))
print(type(b))
print(type(c))
print(type(True))

'''2. Create a complex number with real part 10 and imaginary part 5.
   Display its type, its real part, and its imaginary part.
code:
-----'''
a = 10+5j
print(type(a))
print("Real part:", a.real)
print("imaginary part:",a.imag)

'''3. Display the types of the Boolean value False and the text "False".
code:
-----'''
a = False
b = "False"

print(type(False))
print(type( "False"))

'''4. Give a variable the number 10 and display its type. Give the same
   variable the text "Ten" and display its type again.
code:
------'''
a = 10
b = "Ten"
print(type(a))
print(type(b))

'''Topic 2 — Boolean Values and Comparison Operators
5. Two students scored 75 and 60. Display whether the scores are equal.
code:
-----'''
a = 75
b = 60
print(a==b)

'''6. Two files are 8 MB and 5 MB. Display whether their sizes are different.
code:
-----'''
File_1 = 8
File_2 = 5
print(File_1!=File_2)

'''7. Ravi is 20 and Anita is 22. Display whether Ravi is younger than Anita
   and whether Anita is older than Ravi.
code:
-----'''
Ravi = 20
Anita = 22
print(Ravi < Anita) 
print(Anita > Ravi)

'''8. A student scored 40 and the pass mark is 40. Display whether the
   score is greater than or equal to the pass mark.
code:
-----'''
sm = 40
pm = 40
print(sm >= pm)

'''9. A bag weighs 15 kg and the limit is 15 kg. Display whether the bag's
   weight is less than or equal to the limit.
code:
-----'''
Bw = 15
Lw = 15
print(Bw <= Lw)


'''Topic 3 — Order, Indexing, Slicing, and Length

Use these names in order for questions 10–14:
Raju, Ram, Krishna, Arun, John.

10. Store the names in a list and display them in the given order.
code:
-----'''
name = [ "Raju", "Ram", "Krishna", "Arun", "John"]
print(name)

'''11. Display the third name using a positive index.
code:
-----'''
name = [ "Raju", "Ram", "Krishna", "Arun", "John"]
print(name[2])

'''12. Display the second-last name using a negative index.
code:
-----'''
name = [ "Raju", "Ram", "Krishna", "Arun", "John"]
print(name[-2])

'''13. Use one slice to display the first three names, then another
    slice to display the last two names.
code:
-----'''
name = [ "Raju", "Ram", "Krishna", "Arun", "John"]
print(name[:3])
print(name[3:])

'''14. Display the total number of names. Then display the first name
    using indexing and a one-item list containing it using slicing.
    Show the type of both results.
code:
-----'''
name = [ "Raju", "Ram", "Krishna", "Arun", "John"]
print(len(name))
print(name[0])
print(name[1:2])
print(type(name[0]))
print(type(name[1:3]))











































































