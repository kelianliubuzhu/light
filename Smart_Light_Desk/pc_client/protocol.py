"""
智能灯带通信协议 - 电脑端（指令生成部分）
定义PC与ESP32之间沟通的指令格式。
"""

import json

def create_color_cmd(r=0, g=0, b=0, brightness=100):
    """
    创建一个设置颜色的指令
    参数: r, g, b (0-255), brightness (0-100)
    """
    cmd = {
        "cmd": "set_color",
        "params": {
            "r": r,
            "g": g,
            "b": b,
            "brightness": brightness
        }
    }
    return json.dumps(cmd)  # 转换为JSON字符串发送

def create_pattern_cmd(pattern_name, speed=50):
    """
    创建一个设置特效模式的指令
    参数: pattern_name (如 'rainbow', 'breath'), speed (1-100)
    """
    cmd = {
        "cmd": "set_pattern",
        "params": {
            "pattern": pattern_name,
            "speed": speed
        }
    }
    return json.dumps(cmd)

# 测试代码：你现在就可以运行这个文件来测试
if __name__ == "__main__":
    # 生成一个红色的指令
    red_cmd = create_color_cmd(r=255, g=0, b=0, brightness=80)
    print("红色指令:", red_cmd)
    
    # 生成一个彩虹特效指令
    rainbow_cmd = create_pattern_cmd("rainbow", speed=30)
    print("彩虹指令:", rainbow_cmd)