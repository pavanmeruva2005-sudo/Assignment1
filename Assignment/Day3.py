'''DAY 3 — STRINGS, LIST OPERATIONS, AND TUPLES

Topic 1 — Strings: Indexing, Slicing, Concatenation, and replace()

15. From the word "Python", display the first character, the last
    character, and the number of characters.
code:
-----'''

w = "python"
print(w[0])
print(w[5])
print("number of characters :", len(w))

'''16. Take a slice of "Python" that gives "yth" and display it.
code:
-----'''
w = "python"
print(w[1:4])

'''17. Store "Raju" and "Kumar" separately. Join them with one space
    and display the full name.
code:
-----'''
a = "Raju"
b = "kumar"
c = a+ " " +b
print(c)

'''18. Start with "Raju Kumer". Use replace() to correct the surname to
    "Kumar". Save the result separately and display both strings.
code:
-----'''
a = "Raju kumer"
b = a.replace("kumer","Kumar")

print(a)
print(b)

'''19. In the text "red red blue", replace every "red" with
    "green". Display the new text.
code:
-----'''
a = "red red blue"
b = a.replace("red","green")
print(b)

'''Topic 2 — List CRUD: Create, Read, Update, and Delete

Create and add
20. Create a list containing Raju and Ram. Add Arun at the end
    and display the list.
code:
-----'''
a =["Raju","Ram"]
a.append("Arun")
print(a)

'''21. Create a list containing Raju, Ram, and Arun. Insert Anita
    immediately before Ram and display the list.
code:
-----'''
a =["Raju","Ram","Arun"]
a.insert(1,"Anita")
print(a)

'''22. Start with a list containing Raju and Ram. Add Anita and Arun
    as separate items using one call to extend(). Display the list.
code:
-----'''
a =["Raju","Ram"]
a.extend(["Anita","Arun"])
print(a)

'''Read
23. Create a list containing Ram, Anita, Ram, and Arun. Find the
    index of the first Ram and count how many times Ram appears.
code:
-----'''
a =["Ram","Anita","Ram","Arun"]
print(a.index("Ram"))
print(a.count("Ram"))

'''24. Store 70, 85, 90, and 75 in a list. Display the second mark,
    a slice containing the first two marks, and the list's length.
code:
-----'''
a =[70,85,90,75]
print(a[1])
print(a[0:2])
print(len(a))

'''Update
25. Create a list containing Raju, Ram, and Anita. Replace Ram
    with Ramesh using its position. Display the list and its length.
code:
-----'''
a = ["Raju","Ram","Anita"]
a[1] = "Ramesh"
print(a)
print("length of list:", len(a))

'''26. Put 80, 65, 90, and 75 in a list. Sort the marks from lowest
    to highest and display the list.
code:
-----'''
a = [80,65,90,75]
a.sort()
print(a)


'''27. Create a list containing 80, 65, and 90 in that order. Reverse
    its current order and display the list.
code:
-----'''
a = [80,65,90]
a.reverse()
print(a)


'''Delete
28. Create a list containing Ram, Anita, Ram, and Arun. Remove the
    first Ram by value and display the remaining names.
code:
-----'''
a =["Ram","Anita","Ram","Arun"]
a.remove("Ram")
print(a)


'''29. Create a list containing Raju, Ram, and Anita. Use pop() to
    remove the item at index 1. Display the removed item and the list.
code:
-----'''
a =["Raju","Ram","Anita"]
b = a.pop(1)
print("Removed item :", b)
print("List:",a)

'''30. Create a list containing Raju, Ram, and Anita. Use pop() with
    no index. Display the removed item and the remaining list.
code:
-----'''
a =["Raju","Ram","Anita"]
b = a.pop()
print("Removed item :", b)
print("List:",a)

'''31. Create a list containing Raju, Ram, Anita, and Arun. Use one
    del statement with a slice to delete the first two names.
    Display the remaining list.
code:
-----'''
a =["Raju","Ram","Anita"]
del a[0:2]
print("List:",a)

'''32. Create a list with three names. Empty it using clear(), then
    display the list and its length.
code:
-----'''
a =["Raju","Ram","Anita"]
a.clear()
print("List:",a)
print("length:",len(a))

'''Topic 3 — Tuples: Creation, Reading, and Immutability

33. Store 1920 and 1080 in a tuple. Display the type, the first
    value, the last value, and the length.
code:
-----'''
a = (1920,1080)
print(type(a))
print(a[0])
print(a[1])
print("Length:", len(a))

'''34. Create a tuple containing 80, 90, 80, and 75. Use a slice to
    display the last two scores as a tuple.
code:
-----'''
a = (80,90,80,75)
print(a[2:])
print(type(a))

'''35. Use a tuple containing 80, 90, 80, and 75. Count how often
    80 appears and find the index of its first occurrence.
code:
-----'''
a = (80,90,80,75)
print("count :",a.count(80))
print("Index :",a.index(80))

'''36. Create a tuple containing only the score 80. Display the
    tuple and its type.
code:
-----'''
a = (80,)
print(a)
print(type(a))

'''37. Start with a tuple containing 70, 85, and 90. Create a new
    tuple with the first score corrected to 75 and the other
    scores in the same order. Display both tuples.
code:
-----'''

a = (70,85,90)
new_t = (75,) + a[1:]
print(a)
print(new_t)