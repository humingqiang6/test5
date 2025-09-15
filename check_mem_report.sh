#!/bin/bash

# 检查内存使用情况的脚本
# 作者: Assistant
# 日期: 2023-10-27

echo "-----------------------------"
echo "系统内存使用情况报告"
echo "-----------------------------"
echo

# 获取内存信息
mem_info=$(free -h)
echo "$mem_info"
echo

# 提取并计算使用率
# free -h 的输出单位是 Mi/Gi，需要处理不同的单位
# 使用 awk NF (Number of Fields) 来安全地获取最后一列作为 total
used_mem=$(echo "$mem_info" | awk 'NR==2{print $3}' | sed 's/[MG]i//')
total_mem=$(echo "$mem_info" | awk 'NR==2{print $2}' | sed 's/[MG]i//')

# 使用bc进行浮点数计算
if [[ $total_mem != "0" ]]; then
    usage_percent=$(echo "scale=2; $used_mem / $total_mem * 100" | bc)
    echo "内存使用率: ${usage_percent}%"
else
    echo "无法计算内存使用率。"
fi

echo
echo "-----------------------------"
echo "报告生成完毕"
echo "-----------------------------"
