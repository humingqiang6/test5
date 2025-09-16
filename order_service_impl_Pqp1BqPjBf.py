#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Order Processing Service Implementation
This is a simple implementation of the Thrift service for processing orders.
"""

import sys
import time
import uuid
sys.path.append('/workspace/gen-py')
from order_service import OrderProcessingService
from order_service.ttypes import *

class OrderProcessingHandler:
    def __init__(self):
        # In-memory storage for orders
        self.orders = {}
    
    def createOrder(self, order):
        """
        Create a new order
        """
        # Validate order
        if not order.customerId:
            raise InvalidOrderException("Customer ID is required")
        
        if not order.items or len(order.items) == 0:
            raise InvalidOrderException("Order must have at least one item")
        
        # Generate order ID if not provided
        if not order.orderId:
            order.orderId = str(uuid.uuid4())
        
        # Calculate total amount if not provided
        if order.totalAmount <= 0:
            order.totalAmount = sum(item.price * item.quantity for item in order.items)
        
        # Set default status and timestamp
        order.status = "CREATED"
        if order.timestamp <= 0:
            order.timestamp = int(time.time() * 1000)  # milliseconds
        
        # Store order
        self.orders[order.orderId] = order
        
        print(f"Created order {order.orderId} for customer {order.customerId}")
        return order.orderId
    
    def getOrder(self, orderId):
        """
        Get order details by ID
        """
        if orderId not in self.orders:
            raise OrderNotFoundException(f"Order with ID {orderId} not found")
        
        return self.orders[orderId]
    
    def updateOrderStatus(self, orderId, status):
        """
        Update order status
        """
        if orderId not in self.orders:
            raise OrderNotFoundException(f"Order with ID {orderId} not found")
        
        self.orders[orderId].status = status
        print(f"Updated order {orderId} status to {status}")
        return True
    
    def cancelOrder(self, orderId):
        """
        Cancel an order
        """
        if orderId not in self.orders:
            raise OrderNotFoundException(f"Order with ID {orderId} not found")
        
        self.orders[orderId].status = "CANCELLED"
        print(f"Cancelled order {orderId}")
        return True
    
    def getOrdersByCustomer(self, customerId):
        """
        Get all orders for a customer
        """
        customer_orders = [order for order in self.orders.values() 
                          if order.customerId == customerId]
        return customer_orders

# For testing purposes
if __name__ == "__main__":
    # Create a sample order
    handler = OrderProcessingHandler()
    
    # Create sample order items
    item1 = OrderItem(
        productId="PROD-001",
        productName="Laptop",
        quantity=1,
        price=1200.00
    )
    
    item2 = OrderItem(
        productId="PROD-002",
        productName="Mouse",
        quantity=2,
        price=25.00
    )
    
    # Create an order
    order = Order(
        orderId="",
        customerId="CUST-123",
        items=[item1, item2],
        totalAmount=0.0,
        status="",
        timestamp=0
    )
    
    try:
        # Create the order
        order_id = handler.createOrder(order)
        print(f"Order created with ID: {order_id}")
        
        # Retrieve the order
        retrieved_order = handler.getOrder(order_id)
        print(f"Retrieved order: {retrieved_order}")
        
        # Update order status
        handler.updateOrderStatus(order_id, "PROCESSING")
        
        # Get orders by customer
        customer_orders = handler.getOrdersByCustomer("CUST-123")
        print(f"Customer has {len(customer_orders)} orders")
        
        # Cancel the order
        handler.cancelOrder(order_id)
        
    except InvalidOrderException as e:
        print(f"Invalid order: {e.message}")
    except OrderNotFoundException as e:
        print(f"Order not found: {e.message}")
    except Exception as e:
        print(f"Error: {str(e)}")