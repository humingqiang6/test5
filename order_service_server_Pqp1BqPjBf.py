#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Order Processing Service Server
This is a simple Thrift server for the order processing service.
"""

import sys
import threading
sys.path.append('/workspace/gen-py')

from order_service import OrderProcessingService
from order_service.ttypes import *

from thrift.transport import TSocket
from thrift.transport import TTransport
from thrift.protocol import TBinaryProtocol
from thrift.server import TServer

from order_service_impl_Pqp1BqPjBf import OrderProcessingHandler

def main():
    handler = OrderProcessingHandler()
    processor = OrderProcessingService.Processor(handler)
    transport = TSocket.TServerSocket(host='127.0.0.1', port=9090)
    tfactory = TTransport.TBufferedTransportFactory()
    pfactory = TBinaryProtocol.TBinaryProtocolFactory()
    
    server = TServer.TThreadedServer(processor, transport, tfactory, pfactory)
    
    print("Starting Thrift server on port 9090...")
    server.serve()

if __name__ == '__main__':
    main()