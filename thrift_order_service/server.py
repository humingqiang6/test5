#!/usr/bin/env python3

import sys
import glob
sys.path.append('gen-py')

from order_service import OrderService
from order_service.ttypes import *

from thrift.transport import TSocket
from thrift.transport import TTransport
from thrift.protocol import TBinaryProtocol
from thrift.server import TServer

import logging
logging.basicConfig(level=logging.INFO)

class OrderServiceHandler:
    def __init__(self):
        self.orders = {}
        self.order_counter = 1
    
    def createOrder(self, request):
        logging.info(f"Creating order for {request.customerName}")
        
        # Вычисляем общую сумму заказа
        total_amount = sum(item.quantity * item.price for item in request.items)
        
        # Создаем новый заказ
        order = Order(
            orderId=self.order_counter,
            customerName=request.customerName,
            customerEmail=request.customerEmail,
            items=request.items,
            totalAmount=total_amount,
            status="CREATED",
            timestamp=1623456789  # Фиктивная метка времени
        )
        
        # Сохраняем заказ
        self.orders[self.order_counter] = order
        self.order_counter += 1
        
        response = CreateOrderResponse(
            success=True,
            message="Order created successfully",
            order=order
        )
        return response
    
    def getOrder(self, request):
        logging.info(f"Getting order {request.orderId}")
        
        if request.orderId not in self.orders:
            raise OrderNotFoundException(f"Order with ID {request.orderId} not found")
        
        return self.orders[request.orderId]
    
    def updateOrderStatus(self, orderId, status):
        logging.info(f"Updating order {orderId} status to {status}")
        
        if orderId not in self.orders:
            raise OrderNotFoundException(f"Order with ID {orderId} not found")
        
        self.orders[orderId].status = status
        return True
    
    def getOrdersByCustomer(self, customerEmail):
        logging.info(f"Getting orders for customer {customerEmail}")
        
        customer_orders = [
            order for order in self.orders.values() 
            if order.customerEmail == customerEmail
        ]
        return customer_orders

if __name__ == '__main__':
    handler = OrderServiceHandler()
    processor = OrderService.Processor(handler)
    transport = TSocket.TServerSocket(host='127.0.0.1', port=9090)
    tfactory = TTransport.TBufferedTransportFactory()
    pfactory = TBinaryProtocol.TBinaryProtocolFactory()
    
    server = TServer.TSimpleServer(processor, transport, tfactory, pfactory)
    
    logging.info("Starting Python Thrift OrderService server on port 9090...")
    server.serve()