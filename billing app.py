
import pywhatkit
print("welcome to 7/11 billing software")

lists={ "apple": 180,"banana": 60,"tomato": 40,"onion": 35,"potato": 30,"carrot": 50,"garlic": 150,"ginger": 100,"spinach": 20,"coriander": 15,"milk": 64,"curd": 75,"paneer": 90,
  "butter": 60,"cheese": 130,"bread": 40, "eggs": 60,"chicken": 240,"fish": 350,"rice": 70,"atta": 60,"maida": 45,"toordal": 140,"moongdal": 120,"chanadal": 90,
  "sugar": 45,"salt": 20,"oil": 130,"ghee": 500,"chilipowder": 60,"turmeric": 40, "cumin": 80,"garammasala": 70,"tea": 90,"coffee": 150,"biscuits": 30,"chocolates": 45, "chips": 20, "oats": 180,
  "honey": 160, "jam": 120,"ketchup": 100,"shampoo": 150,"soap": 40,"bodywash": 200,"toothpaste": 50,"deodorant": 180,"laundrydet": 220,"dishwash": 100,"tissue": 80
}

print("================================================WE HAVE BASIC GROCERIES IN STORE=============================================")

# Loop continuously until a valid item in stock is entered
while True:
    item_name = input("enter the item name:").lower().strip()

    if item_name in lists:
        break  # Exit the loop since the item is in stock
    else:
        print("sorryy we dont have that product in stock. Please try again.\n")

# Calculations run after a valid item is secured
quantity = int(input("enter the quantity:"))
prices = lists[item_name]
sub_tot = prices * quantity
tax = sub_tot * 0.05
tot = tax + sub_tot

# FIXED: Added missing 'f' prefixes to ensure variables render correctly
receipt_msg = (
    f"\n------Receipt-------\n"
    f"Item name: {item_name}\n"
    f"Quantity: {quantity}\n"
    f"Sub total: {sub_tot}\n"
    f"Tax (5%): {tax}\n"
    f"Total Bill: {tot}\n"
    f"----------------------\n"
    f"------ THANK U FOR SHOPPING------"
)
print(receipt_msg)
with open("C:\\Users\\Welcome\\Desktop\\7_11 bills.txt",'a', encoding="utf_8") as file:
          file.write(receipt_msg)


a = input("\n Would u like the recipt sent to ur whatsapp (yes/no)").lower().strip()
if a == "yes":
    while True:
        mobile = input("enter ur mobile number with the letter+: ").strip()
        
        if mobile.startswith('+') and mobile[1:].isdigit() and len(mobile) >= 11:
            break 
        else:
            print(" Invalid number! Please enter a valid country code and mobile number.")

    print("********WE WILL SEND THE BILL TO UR WHATSAPP******** ")
    pywhatkit.sendwhatmsg_instantly(phone_no=mobile, message=receipt_msg)
else:
    print("have a great day")

print("============================THANKU FOR SHOPPING WITH US============================")
