text ="gamming"
ch = input("enter the character:")

index =text.find(ch)
if index != -1:
    print("index of the character:" , index)
else:
    print("character is not present")    