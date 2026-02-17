

header = """Book Store Receipt
==================="""


line = "Book Title:{}- ₹{}"

item1 = line.format("Python Basics", 450)
item2 = line.format("Data Science", 600)


total = 450 + 600
total_line = "Total:${}".format(total)

thanks = "Thank you for shopping with us!"

receipt = header + "\n" + item1 + "\n" + item2 + "\n" + total_line + "\n" + thanks

print(receipt.upper())
