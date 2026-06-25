password=input( "enter a password: ")
score=0
if len(password) >=8:
     score+=1
if any(char.isupper() for char in password):
     score+=1
if any(char.isdigit() for char in password):
     score+=1
special_characters="!@#$%^&*()_=-[]{}|;:,.<>?"
if any(char in special_characters for char in password):
     score+=1
print("\nPassword Analysis")
print("------------------")
print("length:", len(password))
if score <= 1:
    print ("Strength: weak ❌")
elif score <=3:
     print("strength: medium ⚠️")
else:
     print("Strength: strong 🔐")

