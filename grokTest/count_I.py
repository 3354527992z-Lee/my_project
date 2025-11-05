def count(strInput):
    count = 0

    for i in strInput:
        if i == "i":
            count += 1
    return count

print(count("supercalifragilisticexpialidocious"))
