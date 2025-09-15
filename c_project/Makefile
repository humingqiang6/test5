# Компилятор
CC = gcc

# Флаги компилятора
CFLAGS = -Wall -Wextra -std=c99

# Имя исполняемого файла
TARGET = program

# Исходные файлы
SOURCES = main.c

# Объектные файлы
OBJECTS = $(SOURCES:.c=.o)

# Правило по умолчанию
all: $(TARGET)

# Правило для компиляции программы
$(TARGET): $(OBJECTS)
	$(CC) $(OBJECTS) -o $(TARGET)

# Правило для компиляции .c файлов в .o файлы
%.o: %.c
	$(CC) $(CFLAGS) -c $< -o $@

# Очистка проекта
clean:
	rm -f $(OBJECTS) $(TARGET)

# Переустановка проекта
rebuild: clean all

.PHONY: all clean rebuild