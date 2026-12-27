attemp = 3 
while attemp > 0 :
    filename = input("name file(trys left)")
    try :
        with open(filename,'r') as f:
            print(f.read())
            break
    except FileNotFoundError : 
        print ("file not founded")
        attemp -= 1
else:
        print("access denide")