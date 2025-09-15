# Сервис обработки заказов (Thrift)

Этот проект реализует сервис обработки заказов с использованием Apache Thrift.

## Структура проекта

- `order_service.thrift` - Определение сервиса Thrift
- `generated/` - Сгенерированный код Python
- `order_server.py` - Реализация сервера
- `order_client.py` - Тестовый клиент

## Установка зависимостей

```bash
pip install thrift
```

## Генерация кода

```bash
thrift -r --gen py -out ./generated order_service.thrift
```

## Запуск сервера

```bash
python3 order_server.py
```

Сервер будет запущен на порту 9090.

## Тестирование с помощью клиента

```bash
python3 order_client.py
```

## Описание API

### Типы данных

- `OrderStatus`: перечисление статусов заказа (PENDING, CONFIRMED, SHIPPED, DELIVERED, CANCELLED)
- `OrderItem`: элемент заказа (ID продукта, название, количество, цена)
- `Order`: заказ (ID заказа, ID клиента, список элементов, общая сумма, статус, адрес доставки, дата создания)
- `CreateOrderRequest`: запрос на создание заказа
- `CreateOrderResponse`: ответ на создание заказа
- `GetOrderRequest`: запрос на получение заказа
- `GetOrderResponse`: ответ на получение заказа

### Методы сервиса

1. `createOrder(CreateOrderRequest request)`: создает новый заказ
2. `getOrder(GetOrderRequest request)`: получает информацию о заказе по ID
3. `updateOrderStatus(string order_id, OrderStatus new_status)`: обновляет статус заказа

## Пример использования

Клиент создает заказ с двумя товарами (ноутбук и мышь), затем получает информацию о заказе и обновляет его статус на "подтвержден".