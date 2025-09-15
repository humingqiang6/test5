#!/usr/bin/env python3

import sys
from thrift import Thrift
from thrift.transport import TSocket
from thrift.transport import TTransport
from thrift.protocol import TBinaryProtocol

# Импортируем сгенерированные классы
sys.path.append('/workspace/generated')
from order_service import OrderService
from order_service.ttypes import *

def main():
    try:
        # Создаем подключение к серверу
        transport = TSocket.TSocket('127.0.0.1', 9090)
        transport = TTransport.TBufferedTransport(transport)
        protocol = TBinaryProtocol.TBinaryProtocol(transport)
        client = OrderService.Client(protocol)
        
        # Открываем соединение
        transport.open()
        
        # Создаем тестовый заказ
        item1 = OrderItem(
            product_id="P001",
            product_name="Laptop",
            quantity=1,
            price=1200.00
        )
        
        item2 = OrderItem(
            product_id="P002",
            product_name="Mouse",
            quantity=2,
            price=25.00
        )
        
        create_request = CreateOrderRequest(
            customer_id="CUST001",
            items=[item1, item2],
            shipping_address="123 Main St, City, Country"
        )
        
        # Отправляем запрос на создание заказа
        print("Creating order...")
        create_response = client.createOrder(create_request)
        print(f"Success: {create_response.success}")
        print(f"Message: {create_response.message}")
        if create_response.order:
            print(f"Order ID: {create_response.order.order_id}")
            print(f"Total Amount: ${create_response.order.total_amount}")
            print(f"Status: {OrderStatus._VALUES_TO_NAMES[create_response.order.status]}")
        
        order_id = create_response.order.order_id if create_response.order else None
        
        if order_id:
            # Получаем заказ по ID
            print("\nGetting order...")
            get_request = GetOrderRequest(order_id=order_id)
            get_response = client.getOrder(get_request)
            print(f"Success: {get_response.success}")
            print(f"Message: {get_response.message}")
            if get_response.order:
                print(f"Order ID: {get_response.order.order_id}")
                print(f"Customer ID: {get_response.order.customer_id}")
                print(f"Total Amount: ${get_response.order.total_amount}")
                print(f"Status: {OrderStatus._VALUES_TO_NAMES[get_response.order.status]}")
                
                # Обновляем статус заказа
                print("\nUpdating order status to CONFIRMED...")
                update_response = client.updateOrderStatus(order_id, OrderStatus.CONFIRMED)
                print(f"Success: {update_response.success}")
                print(f"Message: {update_response.message}")
                if update_response.order:
                    print(f"New Status: {OrderStatus._VALUES_TO_NAMES[update_response.order.status]}")
        
        # Закрываем соединение
        transport.close()
        
    except Thrift.TException as tx:
        print(f"Thrift exception: {tx.message}")

if __name__ == '__main__':
    main()