"""
一个简单的测试脚本，用于后期测试PC与ESP32的通信
"""
from protocol import create_color_cmd, create_pattern_cmd
import requests  # 用于发送HTTP请求

# 生成测试指令
print("生成的测试指令:")
print(create_color_cmd(r=0, g=255, b=0, brightness=80))
print(create_pattern_cmd("breath", speed=20))

# 注意：以下代码需要等ESP32的Web服务器搭建好后才能取消注释运行
# ESP32_IP = "192.168.X.X"  # 替换为ESP32的实际IP
# response = requests.get(f"http://{ESP32_IP}/command?data=" + create_color_cmd(...))
# print("服务器响应:", response.text)