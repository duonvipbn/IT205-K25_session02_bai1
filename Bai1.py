"""
Phân tích lỗi
 Luồng sẽ chạy từ trên xuống dưới
 do > 1000 trên 120 nên
 heart_rate 135 > 100 sẽ in ra yellow mà không in ra đỏ
 nguyên nhân red bị bỏ qua tại vì yellow ở trên đã thực hiên trước


"""

heart_rate = int(input("Nhap nhip tim: "))

if heart_rate > 120:
    print("Red")
elif heart_rate > 100:
    print("Yellow")
elif heart_rate < 60:
    print("Blue")
else:
    print("Green")
    
print("completed")