import re
text = "订单 A1001 金额 320 元，订单 B2045 金额 89 元，客服电话 400-8888-6666"
nums = re.findall(r"金额 (\d+)", text)
print(nums)
print(re.sub(r"\d+", "#", text))