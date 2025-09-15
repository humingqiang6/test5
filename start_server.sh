#!/bin/bash
cd /workspace
python3 -m uvicorn simple_fastapi_app:app --host 0.0.0.0 --port 8000