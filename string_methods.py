#Built in Methods - String method only works on strings
user_input = "  Hello, World!  "

#Can add stipped up here instead of ^
#user_input_stripped = user_input.strip() - will apply to all

print(f"Original: '{user_input}'")
print(f"Stripped: ''{user_input.strip()}'") #Removes whitespace from both ends of a string
print(f"Lower: '{user_input.lower()}'")
print(f"Upper: '{user_input.upper()}'")
print(f"Title: '{user_input.title()}'") #Capitalizes first letter

clean_input = user_input.strip().title()
print(f"Cleaned: {clean_input}")

#Real-World Example: Clean user names
names = ["   alice SMITH ", "BOB Jones", "   Charlie Brown  "]
cleaned_names = []
for name in names:
    clean_name = name.strip().title()
    cleaned_names.append(clean_name)
print("Cleaned Names: ", cleaned_names)

#Finding and Counting
#           01234567
sentence = "Python is amazing and Python is fun and Python is powerful"
print(f"Count of 'Python': {sentence.count('Python')}") #gives 3
print(f"First 'is' at position: {sentence.find('is')}") #gives 7, counts by index
print(f"Last 'is' at position: {sentence.rfind('is')}") #gives 47

#Checking String Properties
print(f"Starts with 'Python': {sentence.startswith('Python')}") #gives True, will only give true or false
print(f"Ends with 'powerful': {sentence.endswith('powerful')}") #gives True, will only give true or false
print(f"Contains 'amazing': {'amazing' in sentence}") #gives True, will only give true or false

#Replacing Text - using (" ", "") as variables removes all spaces
new_sentence = sentence.replace("Python", "Programming")
print(f"Replaced: {new_sentence}")

#Replace only first occurance
first_only = sentence.replace("Python", "Programming", 1)
print(f"First only: {first_only}")

#Validation examples
username = "alice123"
email = "user@example.com"
print(f"Username is alphanumeric: {username.isalnum()}") #checks for numbers and letters #check for number only - .isdigit()
print(f"Contains @ symbol: {'@' in email}")


def parse_person_data(data_line):
    """Parse a CSV line into person info"""
    fields = data_line.split(",") #fields becomes list
    if len(fields) >= 4:
        name, age, job, city = fields[:4]
        return {
            "name": name.strip().title(),
            "age": age.strip(),
            "job": job.strip().title(),
            "city": city.strip().title(),
        } 
    return None

#Function to format person info
def format_person(person_data):
    """Format person data into a readable string"""
    if person_data:
        return f"{person_data['name']} ({person_data['age']}) works as {person_data['job']} in {person_data['city']}"
    return "Invalid Data"

#Function to create shopping list display
def format_shopping_list(items, separator=", "):
    """Create a formatted shopping list string"""
    if not items:
        return "No items in list"
    return f"Shopping List: {separator.join(items)}"

#Using our functions
