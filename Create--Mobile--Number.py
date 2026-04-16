import re 

pattern = re.compile(r'^(?:0|91)?[6-9]\d{9}$') 
 
mobile = input("Enter mobile number: ") 
 
if re.match(pattern, mobile): 
 print("Valid mobile number.") 
else: 
 print("Invalid mobile number.")