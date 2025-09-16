#!/bin/bash

# Генерируем случайное имя файла
RANDOM_NUM=$(shuf -i 1000-9999 -n 1)
FILENAME="process_list_${RANDOM_NUM}.txt"

# Получаем список процессов и сохраняем в файл
ps aux > "$FILENAME"

echo "Список процессов сохранен в файл: $FILENAME"