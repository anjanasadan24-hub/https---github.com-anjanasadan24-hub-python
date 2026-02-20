attendance = [18,20,19,15,21]
count = 0
total_att = 0
for x in attendance:
    total_att += x
    if x >= 20 :
        print("FULL")
        count += 1
    else :
        print("NOT FULL")

print(count)
print(total_att)
