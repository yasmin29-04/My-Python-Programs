#function to reverse a string
def reverse_string(string):
    reverse_string = string[::-1]
    return reverse_string
#read the string from the user
text = input("Enter a string:")
#reverse the string using the function
reverse_text = reverse_string(text)
#display the reversed string
print("Reversed string:",reverse_text)
    
