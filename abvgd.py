letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
file_path = 'data.txt'
file_mystery = 'encrypted.txt'
with open(file_path) as original:
    lines = original.read()
    print(lines)
    with open(file_mystery, 'a') as encrypted:
         newlines = lines
         for i in range(len(lines)):
             y = 0
             
             newlines[y] = letters.index(newlines+1)
             y += 1
             print(newlines)
         encrypted.writelines(lines)