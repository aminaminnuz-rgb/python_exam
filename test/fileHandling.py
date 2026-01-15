try:
    with open("data.txt","r")as f:
        lines = f.readlines()

    removeLine = "maths\n"

    with open("data.txt","w")as f:
        for line in lines:
            if line != removeLine:
                f.write(line)

    print("Successfully Removed that line")       

except FileNotFoundError:
    print("Not Found")

except Exception as e:
    print("erroe:",e)