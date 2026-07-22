print("請輸入身高(公尺):",end="")
m=input()
print("請輸入體重(公斤):",end="")
kg=input()
bmi=float(kg)/((float(m)**2))
print(f"你的BMI={bmi:.2}")
if bmi < 18.5:
    print("過輕")
elif 18.5 <= bmi < 24:
    print("正常")
elif 24 <= bmi < 27:
    print("過重")
else:
    print("肥胖")