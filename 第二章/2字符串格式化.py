"""
%s 占位符
% 我要占位
s 将变量变成字符串放入占位的地方
%d 整数
%f 浮点数
"""

class_num = 57
avg_salary = 16781
massage = 'python，北京%s期，毕业平均薪资%s' % (class_num, avg_salary)
print(massage)
name = "牛马"
set_up_year = 2003
stock_c = 12.33
massage = "我是：%s，出生是：%d，今天的股价是：%f" % (name, set_up_year, stock_c)
print(massage)