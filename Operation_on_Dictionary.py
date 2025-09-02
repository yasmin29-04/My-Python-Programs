#define a dictionary
Student_scores = {
    "John": 85,
    "Alice": 92,
    "Bob": 78,
    "Emily": 95
    }
#perform operations on the dictionary
print("Accessing values:")
print("John's score:",Student_scores["John"])
print("\n Modifying value:")
Student_scores["Alice"]=90
print("Updated score for Alice:",Student_scores["Alice"])
print("\n Adding key_value pair:")
Student_scores["David"] = 88
print("Added David's score:",Student_scores["David"])
print("Bob's score removed")
Student_scores.pop("Bob")
print("\n Iterating through keys and values:")
for name,score in Student_scores.items():
    print(name,"Scored",score)
