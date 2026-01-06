num_list = input().split()

new_list = []
for item in num_list:
    num = int(item)
    new_list.append(num)
    
new_set = set(new_list)
num_list = list(new_set)
num_list.sort()
print(num_list)
