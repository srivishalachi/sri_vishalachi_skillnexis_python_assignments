# Word Counter from Text File
# Count number of words, lines, and characters.

f = open("assign_2.txt","r")
content = f.read()
print("The number of words :",len(content.split()))
print("The number of lines :",len(content.splitlines()))
print("The total characters :",len(content))

f.close()

    