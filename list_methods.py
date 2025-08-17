#List Methods
shopping_cart = []
print("Empty Cart: ", shopping_cart)

#Adding single items
shopping_cart.append("milk")
shopping_cart.append("bread")
print("After append", shopping_cart)

#Adding at a specific position - uses index position
shopping_cart.insert(0, "eggs")
shopping_cart.insert(2, "cheese")
print("After Insert: ", shopping_cart)

#Adding Multiple Items
more_items = ["butter", "yogurt"]
shopping_cart.extend(more_items)
print("After Extend: ", shopping_cart)

#Removing Items
shopping_cart.remove("bread")
print("After Remove: ", shopping_cart)

#Pop (removes and returns)
last_item  = shopping_cart.pop()
print(f"Removed: {last_item}")
print("Cart Now: ", shopping_cart)

first_item  = shopping_cart.pop(0)
print(f"Removed: {first_item}")
print("Cart Now: ", shopping_cart)

#Function to calculate comprehensive stats
def analyze_scores(scores):
    """Calculate comprehensive stats for a list of scores"""
    if not scores:
        return "No scores to analyze"
    
    stats = {
        "count": len(scores),
        "total": sum(scores),
        "average": sum(scores) / len(scores),
        "highest": max(scores),
        "lowest": min(scores),
        "range": max(scores) - min(scores)
    }

    return stats

def categorize_scores(scores, passing_grade=70):
    """Categorize scores into passing and failing"""
    passing = []
    failing = []

    for score in scores:
        if score >= passing_grade:
            passing.append(score)
        else:
            failing.append(score)

    return {
        "passing": passing,
        "failing": failing,
        "pass_rate": len(passing) / len(scores) * 100 if scores else 0
    }

#Function to get top performers
def get_top_performers(scores, names, top_n=3):
    """Get the top N performers with their names"""
    if len(scores) != len(names):
        return "Error: Scores and names list must be the same length"
    
    #Combine scores and names, then sort by score
    combined = list(zip(names, scores)) #combines into list of tuples
    combined.sort(key=lambda x: x[1], reverse=True) #not in lesson 6

    return combined[:top_n]

#Using our function
test_scores = [85, 92, 78, 95, 88, 76, 90]
student_names = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "Grace"]

#Analyze the scores
stat = analyze_scores



#Checking List Contents
students = ["Alice", "Bob", "Diana", "Charlie"]
print("Students: ", students)

#Membership Testing
print(f"Is 'Alice' in class: {'Alice' is students}") #Will give true
print(f"Is 'Eve' in class: {'Alice' is students}")   #Will give false

#Safe Operations
def safe_remove(lst, item):
    if item in lst:
        list.remove(item)
        return f"Removed: {item}"
    else:
        return f"{item} not found"
    
print(safe_remove(students, "Bob"))
print(safe_remove(students, "Eve"))
print("Students Now: ", students)

#Mixed List with Mixed Data
mixed_list = [1, "hello", 2.5, True, [1, 2, 3]]
print("Mixed List: ", mixed_list)

#Filter by type
numbers_only = []
strings_only = []

for item in mixed_list:
    if isinstance(item, (int, float)) and not isinstance(item, bool):
        numbers_only.append(item)
    elif isinstance(item, str):
        strings_only.append(item)

print("Numbers: ", numbers_only)
print("Strings: ", strings_only)


#Clear all elements
test_list = [1, 2, 3, 4, 5, 6]
print("Before Clear: ", test_list)
test_list.clear()
print("After Clear: ", test_list)

# .enumerate() - get index and value
fruits = ["apple", "banana", "orange"]
print("Using Enumerate: ")
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

print("\nWith Custom Start")
for position, fruit in enumerate(fruits, start=1):
    print(f"#{position}: {fruit}")

# .zip() - combine multiple lists
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
cities = ["New York", "Orlando", "Miami"]

print("\n Using zip: ")
for name, age, city in zip(names, ages, cities):
    print(f"{name} ({age}) lives in {city}")

#Creating a list of tuples
combined = list(zip(names, ages))
print("Combined List: ", combined)

#Built in Sorted functions for numbers
numbers = [3, 1, 2, 5, 7, 9, 4, 5, 2]
print("Original", numbers)
print("Sorted: ", sorted(numbers))
print("Reverse Sorted: ", sorted(numbers, reverse=True))

#Sorting Strings
words = ["python", "java", "javascript", "go"]
print("\nWords: ", words)
print("Alphabetical: ", sorted(words))
print("By Length: ", sorted(words, key=len))
print("By Length (desc): ", sorted(words, key=len, reverse=True))

# .type() and .isinstance()
sample_data = [42, "hello", 3.14, True, [1, 2, 3]]
print("\n Type Checking")
for item in sample_data:
    print(f"{item} is {type(item).__name__}") #.__name__ - gives the name of type only with out < >

# isinstance for safe type checking
print("\nFiltering by type: ")
numbers_only = [x for x in sample_data if isinstance(x, (int, float)) and not isinstance(x, bool)]
strings_only = [x for x in sample_data if isinstance(x, (str))]
#same as ^
# for item in mixed_list:
#     if isinstance(item, (int, float)) and not isinstance(item, bool):
#         numbers_only.append(item)
#     elif isinstance(item, str):
#         strings_only.append(item)

print("Numbers: ", numbers_only)
print("Strings: ", strings_only)


# .any() and .all()
test_scores = [85, 92, 78, 95]
print(f"\nAll scores >= 70: {all(score >= 70 for score in test_scores)}") #gives True or False
print(f"\nAny scores >= 90: {any(score >= 90 for score in test_scores)}") #gives True or False

# .range() for generating sequences
print("\nUsing Range: ")
print("Range(5):", list(range(5)))
print("Range(2, 8):", list(range(2, 8)))
print("Range(0, 10, 2):", list(range(0, 11, 2)))