#!/usr/bin/env python3

import sys
import time
from concurrent.futures import ThreadPoolExecutor

sys.path.append('gen-py')

from order_service import OrderService
from order_service.ttypes import *

from thrift.server import TServer
from thrift.transport import TSocket
from thrift.transport import TTransport
from thrift.protocol import TBinaryProtocol

class OrderServiceHandler:
    def __init__(self):
        self.orders = {}
        self.customer_orders = {}
        self.order_id_counter = 1
    
    def createOrder(self, request):
        # Валидация запроса
        if not request.customerName:
            raise OrderException("Customer name is required")
        
        if not request.items:
            raise OrderException("Order must contain at least one item")
        
        if request.totalAmount <= 0:
            raise OrderException("Total amount must be positive")
        
        # Создание нового заказа
        order_id = self.order_id_counter
        self.order_id_counter += 1
        
        order = Order()
        order.id = order_id
        order.customerName = request.customerName
        order.items = request.items[:]
        order.totalAmount = request.totalAmount
        order.status = "CREATED"
        
        # Сохранение заказа
        self.orders[order_id] = order
        
        # Добавление заказа к списку заказов клиента
        if request.customerName not in self.customer_orders:
            self.customer_orders[request.customerName] = []
        self.customer_orders[request.customerName].append(order_id)
        
        print(f"Created order #{order_id} for customer {request.customerName}")
        return order_id
    
    def getOrder(self, orderId):
        if orderId not in self.orders:
            raise OrderException(f"Order #{orderId} not found")
        return self.orders[orderId]
    
    def updateOrderStatus(self, orderId, status):
        if orderId not in self.orders:
            raise OrderException(f"Order #{orderId} not found")
        
        if not status:
            raise OrderException("Status cannot be empty")
        
        self.orders[orderId].status = status
        print(f"Updated order #{orderId} status to {status}")
        return True
    
    def getOrdersByCustomer(self, customerName):
        if not customerName:
            raise OrderException("Customer name is required")
        
        order_ids = self.customer_orders.get(customerName, [])
        customer_orders = []
        
        for order_id in order_ids:
            if order_id in self.orders:
                customer_orders.append(self.orders[order_id])
        
        return customer_orders

def main():
    handler = OrderServiceHandler()
    processor = OrderService.Processor(handler)
    transport = TSocket.TServerSocket(host="0.0.0.0", port=9090)
    tfactory = TTransport.TBufferedTransportFactory()
    pfactory = TBinaryProtocol.TBinaryProtocolFactory()
    
    # Многопоточный сервер
    server = TServer.TThreadPoolServer(processor, transport, tfactory, pfactory)
    
    print("Starting Order Service server on port 9090...")
    server.serve()

if __name__ == '__main__':
    main()