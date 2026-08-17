# Requirements — Your program must:
# ● Accept user input for all four fields
# ● Store information in variables
# ● Display formatted output exactly as shown
# ● Reject empty customer names
# ● Reject invalid email format (must contain @ and a dot)

Customer_name = input("Customer name: ")
if Customer_name:
    Customer_Email = input("Customer email: ")
else:
    print("Customer name is required.")
    exit()
if "@" in Customer_Email and "." in Customer_Email:
    Issue_category = input("Issue category: ")
    Issue_description = input("Issue description: ")
else: 
    print("Invalid email format. Must contain @ and a dot.")
    exit()

print("---------------------------")
print("NEW SUPPORT TICKET")
print("---------------------------")
print("Customer name:", Customer_name)
print("Customer email:", Customer_Email)
print("Issue category:", Issue_category)
print("Issue description:", Issue_description)
