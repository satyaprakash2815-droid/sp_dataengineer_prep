"""
PYTHON LIST METHODS - COMPLETE PRACTICAL EXAMPLES
================================================

This file demonstrates all 11 built-in Python list methods:
"""

print("=" * 60)
print("PYTHON LIST METHODS")
print("=" * 60)

# 1. append() - adds ONE item to the end of the list
print("\n1. append()")
fruits = ["apple", "banana"]
fruits.append("mango")
print("After append:", fruits)
# Output: ['apple', 'banana', 'mango']


# 2. extend() - adds all items from an iterable to the end
print("\n2. extend()")
fruits = ["apple", "banana"]
fruits.extend(["mango", "orange"])
print("After extend:", fruits)
# Output: ['apple', 'banana', 'mango', 'orange']


# 3. insert() - inserts an item at a specific index
print("\n3. insert()")
fruits = ["apple", "banana", "mango"]
fruits.insert(1, "orange")  # Insert at index 1
print("After insert:", fruits)
# Output: ['apple', 'orange', 'banana', 'mango']


# 4. remove() - removes the FIRST matching value
print("\n4. remove()")
numbers = [10, 20, 30, 20, 40]
numbers.remove(20)
print("After remove:", numbers)
# Output: [10, 30, 20, 40]
# Note: Raises ValueError if the value is not present.


# 5. pop() - removes and RETURNS an item; defaults to the last item
print("\n5. pop()")
numbers = [10, 20, 30, 40]
removed_last = numbers.pop()
print("Popped item:", removed_last)
print("List now:", numbers)

removed_at_index = numbers.pop(1)
print("Item popped from index 1:", removed_at_index)
print("List now:", numbers)
# Note: Raises IndexError if the list is empty or the index is invalid.


# 6. clear() - removes all items from the list
print("\n6. clear()")
numbers = [10, 20, 30]
numbers.clear()
print("After clear:", numbers)
# Output: []


# 7. index() - returns the index of the FIRST matching value
print("\n7. index()")
fruits = ["apple", "banana", "mango", "banana"]
position = fruits.index("banana")
print("First index of banana:", position)
# Output: 1
# Optional: fruits.index("banana", 2) searches from index 2 onward.
# Raises ValueError if the value is not found.


# 8. count() - returns how many times a value occurs
print("\n8. count()")
numbers = [10, 20, 10, 30, 10, 40]
frequency = numbers.count(10)
print("Count of 10:", frequency)
# Output: 3


# 9. sort() - sorts the ORIGINAL list in place
print("\n9. sort()")
numbers = [40, 10, 30, 20]
numbers.sort()
print("Ascending:", numbers)

numbers.sort(reverse=True)
print("Descending:", numbers)

names = ["Ravi", "anil", "Kiran"]
names.sort(key=str.lower)
print("Case-insensitive alphabetical order:", names)
# Note: sort() returns None; it changes the original list.


# 10. reverse() - reverses the order of the ORIGINAL list in place
print("\n10. reverse()")
numbers = [10, 20, 30, 40]
numbers.reverse()
print("After reverse:", numbers)
# Output: [40, 30, 20, 10]
# Note: reverse() returns None; it does not sort the list.


# 11. copy() - creates a SHALLOW copy of the list
print("\n11. copy()")
original = [10, 20, 30]
copied = original.copy()
copied.append(40)
print("Original:", original)
print("Copied:", copied)
# Changing the copied outer list does not change the original.
# Note: For nested lists, copy() is shallow; inner objects are shared.


print("\n" + "=" * 60)
print("BONUS: COMMON LIST OPERATIONS (not list methods)")
print("=" * 60)

# len() - number of items
numbers = [10, 20, 30]
print("len(numbers):", len(numbers))

# Membership: in / not in
for NUM in numbers:
    NUM = 20
    if NUM in numbers:
       print("found!")

print("20 in numbers:", 20 in numbers)
print("50 not in numbers:", 50 not in numbers)

# Concatenation with +
print("[1, 2] + [3, 4]:", [1, 2] + [3, 4])

# Repetition with *
print("[1, 2] * 3:", [1, 2] * 3)

# Slicing: creates a new list
letters = ["a", "b", "c", "d", "e"]
print("letters[1:4]:", letters[1:4])
print()
print("Reversing letters[::-1]:", letters[::-1])

# List comprehension
squares = [n ** 2 for n in range(1, 6)]
print("Squares from 1 to 5:", squares)


print("\nAll list-method examples completed!")
