balance=int(input("帳戶餘額"))

if balance>=1000:
    withdraw=int(input("提款金額"))

    if withdraw<=balance:
        print("提款成功")
    else:
        print("餘額不足")
else:
    print("餘額不足，無法提款")
