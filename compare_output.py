#!/usr/bin/env python3
"""
脚本：比较输入文件、程序输出和期望输出的差异
逐行读取输入，运行程序，比较输出与期望结果
"""

import subprocess
import sys
import os

def compare_outputs():
    # 文件路径
    input_file = "2788/6.in"
    expected_file = "2788/6.out"
    program = "./code"
    
    # 检查文件是否存在
    if not os.path.exists(input_file):
        print(f"错误: 输入文件 {input_file} 不存在")
        return
    
    if not os.path.exists(expected_file):
        print(f"错误: 期望输出文件 {expected_file} 不存在")
        return
    
    if not os.path.exists(program):
        print(f"错误: 程序 {program} 不存在")
        return
    
    # 读取输入文件
    try:
        with open(input_file, 'r') as f:
            input_lines = f.readlines()
    except Exception as e:
        print(f"错误: 无法读取输入文件: {e}")
        return
    
    # 读取期望输出
    try:
        with open(expected_file, 'r') as f:
            expected_lines = f.readlines()
    except Exception as e:
        print(f"错误: 无法读取期望输出文件: {e}")
        return
    
    # 运行程序获取实际输出
    try:
        with open(input_file, 'r') as stdin:
            result = subprocess.run([program], stdin=stdin, capture_output=True, text=True)
            
        if result.returncode != 0:
            print(f"错误: 程序执行失败")
            print(f"错误信息: {result.stderr}")
            return
            
        actual_lines = result.stdout.splitlines(keepends=True)
    except Exception as e:
        print(f"错误: 无法运行程序: {e}")
        return
    
    # 比较输出
    print("=" * 60)
    print("比较结果")
    print("=" * 60)
    print(f"输入文件: {input_file}")
    print(f"期望输出: {expected_file}")
    print(f"程序: {program}")
    print()
    
    different_count = 0
    max_lines = max(len(input_lines), len(expected_lines), len(actual_lines))
    
    for i in range(max_lines):
        input_line = input_lines[i].strip() if i < len(input_lines) else "超出范围"
        expected_line = expected_lines[i].strip() if i < len(expected_lines) else "超出范围"
        actual_line = actual_lines[i].strip() if i < len(actual_lines) else "超出范围"
        
        # 去掉实际输出中的 "scm> " 前缀
        if actual_line.startswith("scm> "):
            actual_line = actual_line[5:]
        
        if expected_line != actual_line:
            different_count += 1
            print(f"第 {i+1} 行不同:")
            print(f"  输入:   {input_line}")
            print(f"  期望:   {expected_line}")
            print(f"  实际:   {actual_line}")
            print()
    
    print("=" * 60)
    print("统计信息")
    print("=" * 60)
    print(f"总输入行数: {len(input_lines)}")
    print(f"期望输出行数: {len(expected_lines)}")
    print(f"实际输出行数: {len(actual_lines)}")
    print(f"不同的行数: {different_count}")
    
    if different_count == 0:
        print("✅ 所有输出完全匹配！")
    else:
        print(f"❌ 发现 {different_count} 行差异")
    
    print("=" * 60)

if __name__ == "__main__":
    compare_outputs()
