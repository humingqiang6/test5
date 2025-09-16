# Thrift Order Service

Этот проект демонстрирует реализацию сервиса обработки заказов с использованием Apache Thrift.

## Структура проекта

- `order_service.thrift` - Файл определения Thrift IDL
- `gen-java/` - Сгенерированный Java код
- `gen-py/` - Сгенерированный Python код
- `server.py` - Реализация сервера на Python
- `client.py` - Тестовый клиент на Python

## Установка зависимостей

Для запуска Python сервера и клиента необходимо установить Python библиотеки Thrift:

```bash
pip install thrift
```

## Генерация кода

Если вам нужно перегенерировать код из .thrift файла:

```bash
thrift --gen java --gen py order_service.thrift
```

## Запуск сервиса

1. Запустите сервер:
```bash
python server.py
```

2. В отдельном терминале запустите клиент:
```bash
python client.py
```

## Описание сервиса

Сервис предоставляет следующие функции:
- Создание заказов (createOrder)
- Получение информации о заказе по ID (getOrder)
- Обновление статуса заказа (updateOrderStatus)
- Получение всех заказов клиента (getOrdersByCustomer)

## Структуры данных

- `Order` - Основная структура заказа
- `OrderItem` - Элемент заказа (товар)
- `CreateOrderRequest/Response` - Запрос и ответ для создания заказа
- `GetOrderRequest` - Запрос для получения заказа
- `OrderNotFoundException` - Исключение, когда заказ не найден