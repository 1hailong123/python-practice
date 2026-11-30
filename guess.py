import random
target = random.randint(1, 100)   
count = 0
while True:                      
    guess = int(input("请输入 1-100 的整数："))  
    count += 1                  

    if guess > target:
        print("大了")
    elif guess < target:
        print("小了")
    else:
        print(f"猜中了！答案是 {target}，一共猜了 {count} 次。")
        break                   