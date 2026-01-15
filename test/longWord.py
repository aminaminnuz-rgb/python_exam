try:
    with open("infile.txt","r") as f:
        long_word = ""

        for line in f:
            words = line.split()
            for word in words:
                
                if(len(word) > len(long_word)):
                    long_word = word
    print("Longest Word =\n",long_word)
    print("Length of word =\n",len(long_word))      

except FileNotFoundError:
    print("Not")          


    