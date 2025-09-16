#!/usr/bin/env python3

import sys
import time
sys.path.append('gen-py')

from order_service import OrderService
from order_service.ttypes import *

from thrift import Thrift
from thrift.transport import TSocket
from thrift.transport import TTransport
from thrift.protocol import TBinaryProtocol

def create_sample_order(client, customer_name, items, total_amount):
    """Создание тестового заказа"""
    try:
        request = NewOrderRequest()
        request.customerName = customer_name
        request.items = items
        request.totalAmount = total_amount
        
        order_id = client.createOrder(request)
        print(f"Created order #{order_id} for {customer_name}")
        return order_id
    except OrderException as e:
        print(f"Error creating order: {e.message}")
        return None

def get_order_details(client, order_id):
    """Получение деталей заказа"""
    try:
        order = client.getOrder(order_id)
        print(f"Order #{order.id}:")
        print(f"  Customer: {order.customerName}")
        print(f"  Items: {', '.join(order.items)}")
        print(f"  Total: ${order.totalAmount:.2f}")
        print(f"  Status: {order.status}")
        return order
    except OrderException as e:
        print(f"Error getting order #{order_id}: {e.message}")
        return None

def update_order_status(client, order_id, status):
    """Обновление статуса заказа"""
    try:
        result = client.updateOrderStatus(order_id, status)
        if result:
            print(f"Order #{order_id} status updated to {status}")
        return result
    except OrderException as e:
        print(f"Error updating order #{order_id} status: {e.message}")
        return False

def get_customer_orders(client, customer_name):
    """Получение всех заказов клиента"""
    try:
        orders = client.getOrdersByCustomer(customer_name)
        print(f"\nOrders for {customer_name}:")
        for order in orders:
            print(f"  Order #{order.id}: {', '.join(order.items)} - ${order.totalAmount:.2f} ({order.status})")
        return orders
    except OrderException as e:
        print(f"Error getting orders for {customer_name}: {e.message}")
        return []

def main():
    # Создание подключения к серверу
    try:
        transport = TSocket.TSocket('localhost', 9090)
        transport = TTransport.TBufferedTransport(transport)
        protocol = TBinaryProtocol.TBinaryProtocol(transport)
        client = OrderService.Client(protocol)
        
        # Открытие соединения
        transport.open()
        print("Connected to Order Service")
        
        # Создание тестовых заказов
        print("\n--- Creating Orders ---")
        order1_id = create_sample_order(
            client, 
            "Alice Johnson", 
            ["Pizza Margherita", "Caesar Salad", "Coca-Cola"], 
            24.50
        )
        
        order2_id = create_sample_order(
            client, 
            "Bob Smith", 
            ["Burger", "Fries", "Milkshake"], 
            18.75
        )
        
        order3_id = create_sample_order(
            client, 
            "Alice Johnson", 
            ["Pasta Carbonara", "Garlic Bread", "Mineral Water"], 
            22.00
        )
        
        # Получение деталей заказов
        print("\n--- Order Details ---")
        if order1_id:
            get_order_details(client, order1_id)
        
        # Обновление статуса заказа
        print("\n--- Updating Order Status ---")
        if order1_id:
            update_order_status(client, order1_id, "CONFIRMED")
            update_order_status(client, order1_id, "PREPARING")
        
        # Получение заказов клиента
        print("\n--- Customer Orders ---")
        get_customer_orders(client, "Alice Johnson")
        get_customer_orders(client, "Bob Smith")
        
        # Закрытие соединения
        transport.close()
        print("\nDisconnected from Order Service")
        
    except Thrift.TException as e:
        print(f"Thrift error: {e.message}")

if __name__ == '__main__':
    main()