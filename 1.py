full_name='rahUl Dahal'
print(full_name.title())


password = "Passw@123"
print(password.lower())


movie = "spider-man no way home"
print(movie.tittle())


heading = "annual sports day"
print(heading.upper())


text="hELLO wORLD"
print(text.swapcase())


log ="System error detected, error code 404"
print(log.find("error"))


email = input("Enter email:")
if email.endswith("@gmail.com"):
    print("Valid Gmail ID")
else:
    print("Invalid email")


message ="Get free stuff, free gifts and free coupons now!"
print(message.count("free"))


url = Input("Enter URL:")
if url.startswith("https"):
    print("Secure URL")
else:
    print("Not secure URL")


resume = "I have experience in Java and Python development."
if "Python"in resume"
    print("Python skill found")
else:
    print("Python not found")



log = "Transaction FAILED due to no balance"
print(log.index("FAILDE"))

  
file ="budget_report.pdf"
print(file.endswith(".pdf"))


number = "+977-9841123111"
print(number.startswith("+977"))


url = "https:/www.moha.gov.np/"
print(".gov"in url)


text ="Great service!"
clean_text = text.strip()
print(clean_text)


message ="I hate this, hate it completely"
filtered = message.replace("hate","****")
print(filtered)


filename = "/// student_records.pdf"
clean_name= filename.lstrip("/")
print(clean_name)


price = "Price:$ 120.33"
clean_price = price.rstrip().replace("Price:$","")
print(clean_price)


number ="+977 9841234567"
format = number.replace("-","")
print(formatted)


data = "Aarav,22,Kathmandu,Computer Science"
fields = data.split(",")
for f in fields:
    print(f)



tags = "Python, Coding, Nepal, Tech"
words = tags.split(", ")
result = "#" + " #".join(words)
print(result)



names = "Ram, Shyam, Hari, Sita"
passengers = names.split(", ")
print("Total passengers:", len(passengers))


words = ['The', 'flight', 'departs', 'at', '6AM']
sentence = " ".join(words)
print(sentence)



age = input("Enter age: ")
if age.isdigit():
    print("Valid age")
else:
    print("Invalid age")




username = input("Enter username: ")
if username.isalnum():
    print("Valid username")
else:
    print("Invalid username")





name = input("Enter name: ")
if name.isalpha():
    print("Valid name")
else:
    print("Invalid name")





pin = input("Enter PIN: ")
if pin.isupper():
    print("Valid PIN")
else:
    print("Invalid PIN")




text = input("Enter text: ")
if text.isspace():
    print("Blank field")
else:
    print("Not blank")