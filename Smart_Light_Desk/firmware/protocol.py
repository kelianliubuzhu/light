"""
智能灯带通信协议 - ESP32端（指令解析部分）
"""
import json

def parse_command(json_str):
    """解析从PC收到的JSON指令"""
    try:
        data = json.loads(json_str)
        cmd = data.get("cmd")
        params = data.get("params", {})
        return cmd, params
    except:
        return None, {}

# 示例指令处理函数（后续在main.py中实现）
def handle_command(cmd, params, led_strip):
    """根据解析出的指令执行对应操作"""
    if cmd == "set_color":
        r = params.get("r", 0)
        g = params.get("g", 0)
        b = params.get("b", 0)
        # 这里将来会调用控制灯带的代码
        print(f"[执行] 设置颜色: RGB({r},{g},{b})")
    elif cmd == "set_pattern":
        pattern = params.get("pattern", "solid")
        print(f"[执行] 设置模式: {pattern}")
    else:
        print(f"[未知指令]: {cmd}")