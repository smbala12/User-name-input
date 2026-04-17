# User input excersise
# cannot conatin 12 char
# cannot contain digits
# cannot contain spaces
user = input ("Enter a name that musn't conatin 12 char:")
if len(user) > 12:
    print ("Sorry char cannot contain more than 12 letters")
elif not user.isalpha():
    print ("Cannot have digits")
elif not user.find(" ") == -1:
    print ("Cannot have spaces")
else:
    print (f"Welcome {user}")