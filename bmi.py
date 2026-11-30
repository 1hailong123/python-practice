height=float(input('请输入你的身高:'))
weight=float(input('请输入你的体重:'))
bmi = weight / (height ** 2)
if bmi<18.5:
    print(f'你的 BMI 是 {bmi:.2f}，属于 偏瘦')
elif bmi<24:
    print(f'你的 BMI 是 {bmi:.2f}，属于 正常')
elif bmi<28:
    print(f'你的 BMI 是 {bmi:.2f}，属于 超重')
else:
    print(f'你的 BMI 是 {bmi:.2f}，属于 肥胖')