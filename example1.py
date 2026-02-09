import os
#help(os)
print(dir(os))
print(os.getcwd())
#os.chdir("/home/ubuntu/")
print(os.getcwd())
print(os.listdir())
os.makedirs("/home/ubuntu/dir1",exist_ok=True)
if os.path.isfile("/home/ubuntu/demo.py"):
    print('file exist')
else:
    print("file does not exist")
if os.path.exists("dir1"):
    print("Directory exist")
else:
    print("Directory does not exist")
for curr_pa, dirs, files in os.walk("/home/ubuntu"):
    print(curr_pa, dirs, files)

print(os.path.basename("/home/ubuntu/tmp"))

