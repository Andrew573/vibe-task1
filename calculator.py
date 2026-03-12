import re

def calculator():
    print("简单计算器 - 输入 exit 退出")
    print("支持的运算: + - * / (可带空格或不带空格)")
    
    while True:
        expression = input("\n请输入算式 (如 2 + 3 或 5+10): ").strip()
        
        if expression.lower() == 'exit':
            print("再见!")
            break
        
        try:
            match = re.match(r'^(-?\d+\.?\d*)\s*([+\-*/])\s*(-?\d+\.?\d*)$', expression)
            if not match:
                print("格式错误，请输入如: 2 + 3 或 5+10")
                continue
            
            a, op, b = float(match.group(1)), match.group(2), float(match.group(3))
            
            if op == '+':
                result = a + b
            elif op == '-':
                result = a - b
            elif op == '*':
                result = a * b
            elif op == '/':
                if b == 0:
                    print("错误: 除数不能为零")
                    continue
                result = a / b
            else:
                print("不支持的运算符，仅支持 + - * /")
                continue
            
            print(f"结果: {result}")
        except ValueError:
            print("请输入有效的数字")
        except Exception as e:
            print(f"错误: {e}")

if __name__ == "__main__":
    calculator()
