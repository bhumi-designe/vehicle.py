v = input("Vehicle type: ")
N =int(input("Vehicle number"))
h = int(input("Hours: "))

if v == "Two":
    fee = h * 20
elif v == "Four":
    fee = h * 50
else:
    fee = h * 100

print("Vehicle:", v)
print("Vehicle NUmber:", N)
print("Hours:", h)
print("Parking Fee:", fee)