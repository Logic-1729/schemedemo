#!/usr/bin/env python3
"""
脚本：根据给定行号删除4.in和4.out中的对应行
用法: python3 delete_lines.py 行号1 行号2 行号3 ...
或者: python3 delete_lines.py 开始行号-结束行号
"""

import sys
import os
import shutil

def parse_line_numbers(args):
    """解析命令行参数中的行号"""
    line_numbers = set()
    
    for arg in args:
        if '-' in arg and not arg.startswith('-'):
            # 处理范围，如 "10-15"
            try:
                start, end = map(int, arg.split('-'))
                line_numbers.update(range(start, end + 1))
            except ValueError:
                print(f"警告: 无法解析范围 '{arg}'，跳过")
        else:
            # 处理单个行号
            try:
                line_numbers.add(int(arg))
            except ValueError:
                print(f"警告: 无法解析行号 '{arg}'，跳过")
    
    return sorted(line_numbers, reverse=True)  # 逆序排列，从后往前删除

def delete_lines_from_file(filename, line_numbers):
    """从文件中删除指定行号的行"""
    if not os.path.exists(filename):
        print(f"错误: 文件 {filename} 不存在")
        return False
    
    # 备份原文件
    backup_filename = f"{filename}.backup"
    shutil.copy2(filename, backup_filename)
    print(f"已创建备份文件: {backup_filename}")
    
    try:
        # 读取文件内容
        with open(filename, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        original_count = len(lines)
        deleted_count = 0
        
        # 从后往前删除行（避免行号变化的问题）
        for line_num in line_numbers:
            if 1 <= line_num <= len(lines):
                print(f"删除第 {line_num} 行: {lines[line_num-1].strip()}")
                del lines[line_num-1]
                deleted_count += 1
            else:
                print(f"警告: 行号 {line_num} 超出文件范围 (1-{original_count})")
        
        # 写回文件
        with open(filename, 'w', encoding='utf-8') as f:
            f.writelines(lines)
        
        print(f"文件 {filename}: 原有 {original_count} 行，删除 {deleted_count} 行，剩余 {len(lines)} 行")
        return True
        
    except Exception as e:
        print(f"错误: 处理文件 {filename} 时出错: {e}")
        # 恢复备份
        shutil.copy2(backup_filename, filename)
        print(f"已从备份恢复文件 {filename}")
        return False

def main():
    if len(sys.argv) < 2:
        print("用法:")
        print("  python3 delete_lines.py 行号1 行号2 行号3 ...")
        print("  python3 delete_lines.py 开始行号-结束行号")
        print("  python3 delete_lines.py 10 15-20 25")
        print()
        print("示例:")
        print("  python3 delete_lines.py 5        # 删除第5行")
        print("  python3 delete_lines.py 10-15    # 删除第10-15行")
        print("  python3 delete_lines.py 1 3 5-7  # 删除第1、3、5、6、7行")
        return
    
    # 解析行号
    line_numbers = parse_line_numbers(sys.argv[1:])
    
    if not line_numbers:
        print("错误: 没有有效的行号")
        return
    
    print(f"将要删除的行号: {sorted(line_numbers)}")
    
    # 确认操作
    response = input("确认删除这些行吗？(y/N): ")
    if response.lower() not in ['y', 'yes']:
        print("操作已取消")
        return
    
    # 处理文件
    files = ['4.in', '4.out']
    success_count = 0
    
    for filename in files:
        print(f"\n处理文件: {filename}")
        print("-" * 40)
        if delete_lines_from_file(filename, line_numbers):
            success_count += 1
    
    print(f"\n完成! 成功处理 {success_count}/{len(files)} 个文件")
    
    if success_count == len(files):
        print("✅ 所有文件处理成功")
    else:
        print("❌ 部分文件处理失败，请检查错误信息")

if __name__ == "__main__":
    main()
