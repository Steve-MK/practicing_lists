#create empty list
my_list = []

#append 10, 20, 30, 40
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print( my_list )

#insert 15 in the second position
my_list.insert(1, 15)
print( "After insertion: ", my_list)

#extend my_list with another_list [50, 60, 70]
another_list = [50, 60, 70]
my_list.extend(another_list)
print( "After extension: ", my_list)

#remove last element in my_list
my_list.pop()
print( "After pop: ", my_list)

#sort my_list in ascending order
my_list.sort()
print( "After sort: ", my_list)
#find and print the index value of 30 in my_list
index_of_30 = my_list.index(30)
print("Index of 30: ", index_of_30)