import json

def lambda_handler(event, context):
    """
    AWS Lambda function that returns a success message.
    
    Args:
        event (dict): AWS Lambda event object
        context (object): AWS Lambda context object
        
    Returns:
        dict: Response object with status code and message
    """
    
    # Log that the function was invoked
    print("Lambda function invoked successfully")
    
    # Return a success response
    return {
        'statusCode': 200,
        'body': json.dumps({
            'message': 'Success! The Lambda function executed successfully.',
            'status': 'success'
        })
    }