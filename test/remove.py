try:
    with open("codefile.txt", "r") as f:
        lines = f.readlines()

    with open("codefile.txt", "w") as f:
        for line in lines:
            if not line.strip().startswith("#"):  # remove lines starting with #
                f.write(line)

    print("Comments removed successfully")

except FileNotFoundError:
    print("File not found")


try:
    with open("codefile.txt", "r") as f:
        lines = f.readlines()

    with open("codefile.txt", "w") as f:
        for line in lines:
            code_part = line.split("#")[0]  # take part before #
            if code_part.strip():  # ignore empty lines
                f.write(code_part.rstrip() + "\n")

    print("Comments removed successfully")

except FileNotFoundError:
    print("File not found")



