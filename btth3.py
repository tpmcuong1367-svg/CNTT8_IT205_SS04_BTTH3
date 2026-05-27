num_order = int(input("Nhập số lượng hóa đơn trong ca: "))

while num_order < 0 :
    num_order = int(input("Nhập lại, số lượng hóa đơn trong ca ít nhất phải là 0: "))

    
max_pay = 0
min_pay = 0
for i in range (1,num_order + 1) :
    each_order_pay = float(input("Nhập số tiền khách phải trả: "))
    while each_order_pay < 0:
        each_order_pay = float(input("Số tiền ít nhất phải là 0: "))
    
    if i == 1 :
        max_pay = each_order_pay
        min_pay = each_order_pay
    
    if each_order_pay > max_pay :
        max_pay = each_order_pay

    if each_order_pay < min_pay :
        min_pay = each_order_pay


print("Hóa đơn lớn nhất:", max_pay)
print("Hóa đơn nhỏ nhất:", min_pay)
