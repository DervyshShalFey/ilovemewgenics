file_path = 'data.txt'
file_back = 'backup.txt'

with open(file_path) as f:
    lines = f.readlines()
    print(lines)
    with open(file_back, 'a') as f:
        f.writelines(lines)


