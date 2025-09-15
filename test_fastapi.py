# Test script to verify FastAPI code
try:
    from simple_fastapi_app import app
    print("FastAPI app imported successfully")
    
    # Test creating an item
    from simple_fastapi_app import Item
    test_item = Item(
        name="Test Item",
        description="This is a test item",
        price=100.0
    )
    print("Item model created successfully")
    print(f"Item data: {test_item.dict()}")
    
    # Test the create_item function
    from simple_fastapi_app import create_item
    result = create_item(test_item)
    print(f"Function result: {result}")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()