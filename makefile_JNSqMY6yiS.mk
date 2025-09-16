# 编译器
CC = gcc

# 编译选项
CFLAGS = -Wall -Wextra -std=c99

# 目录
SRC_DIR = src
INC_DIR = include
BUILD_DIR = build

# 源文件
SRCS = $(wildcard $(SRC_DIR)/*.c)

# 目标文件
OBJS = $(SRCS:$(SRC_DIR)/%.c=$(BUILD_DIR)/%.o)

# 目标可执行文件
TARGET = $(BUILD_DIR)/app

# 默认目标
.PHONY: all clean

all: $(TARGET)

# 创建build目录
$(BUILD_DIR):
	mkdir -p $(BUILD_DIR)

# 链接目标文件生成可执行文件
$(TARGET): $(OBJS) | $(BUILD_DIR)
	$(CC) $(OBJS) -o $@

# 编译源文件生成目标文件
$(BUILD_DIR)/%.o: $(SRC_DIR)/%.c | $(BUILD_DIR)
	$(CC) $(CFLAGS) -I$(INC_DIR) -c $< -o $@

# 清理编译生成的文件
clean:
	rm -rf $(BUILD_DIR)

# 重新编译
rebuild: clean all