import subprocess
commands=['ls', 'pwd', 'touch file1']
for cmd in commands:
    res=subprocess.run(cmd, shell=True, check=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print(res.stdout)
    print(res.stderr, end=' ')
