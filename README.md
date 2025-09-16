# Сервис обработки заказов на Thrift

Этот проект реализует сервис обработки заказов с использованием Apache Thrift. Сервис предоставляет функции для создания заказов, получения информации о заказах, обновления статусов заказов и получения заказов по клиентам.

## Структура проекта

- `order_service.thrift` - Файл определения интерфейса Thrift
- `java_service/` - Реализация сервиса на Java
- `python_client/` - Реализация клиента на Python с альтернативным сервером

## Интерфейс сервиса

Сервис предоставляет следующие методы:

1. `createOrder(NewOrderRequest request)` - Создание нового заказа
2. `getOrder(i32 orderId)` - Получение информации о заказе по ID
3. `updateOrderStatus(i32 orderId, string status)` - Обновление статуса заказа
4. `getOrdersByCustomer(string customerName)` - Получение всех заказов клиента

## Запуск Java сервера

1. Убедитесь, что у вас установлен Maven и JDK 11+
2. Перейдите в директорию java_service:
   ```
   cd java_service
   ```
3. Соберите проект:
   ```
   mvn compile
   ```
4. Запустите сервер:
   ```
   mvn exec:java -Dexec.mainClass="com.example.order.OrderServer"
   ```

## Запуск Python сервера

1. Установите зависимости:
   ```
   pip install thrift
   ```
2. Перейдите в директорию python_client:
   ```
   cd python_client
   ```
3. Запустите сервер:
   ```
   python server.py
   ```

## Запуск Python клиента

1. Убедитесь, что сервер запущен
2. В другой консоли перейдите в директорию python_client:
   ```
   cd python_client
   ```
3. Запустите клиент:
   ```
   python client.py
   ```

## Тестирование

Клиент создает несколько тестовых заказов, обновляет статусы и получает информацию о заказах для демонстрации работы сервиса.

## Структура данных

### Order
- `id` (i32) - Уникальный идентификатор заказа
- `customerName` (string) - Имя клиента
- `items` (list<string>) - Список товаров в заказе
- `totalAmount` (double) - Общая сумма заказа
- `status` (string) - Статус заказа

### NewOrderRequest
- `customerName` (string) - Имя клиента
- `items` (list<string>) - Список товаров в заказе
- `totalAmount` (double) - Общая сумма заказа

### OrderException
- `message` (string) - Сообщение об ошибке