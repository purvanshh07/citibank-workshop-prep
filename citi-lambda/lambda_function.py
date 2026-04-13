import json
import os
from pymongo import MongoClient

# 1. Connect to DB (We will inject the MONGO_URI in AWS settings)
MONGO_URI = os.environ.get("MONGO_URI")
client = MongoClient(MONGO_URI)
db = client['citibank_hackathon']
collection = db['transactions']

def lambda_handler(event, context):
    # Standard CORS headers
    headers = {
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Methods': 'OPTIONS,POST,GET',
        'Access-Control-Allow-Headers': 'Content-Type'
    }

    http_method = event.get('httpMethod')

    # Handle React's automatic pre-flight check
    if http_method == 'OPTIONS':
        return {'statusCode': 200, 'headers': headers, 'body': ''}

    try:
        if http_method == 'GET':
            records = list(collection.find({}, {'_id': 0}))
            return {'statusCode': 200, 'headers': headers, 'body': json.dumps(records)}

        elif http_method == 'POST':
            body = json.loads(event.get('body', '{}'))
            collection.insert_one(body)
            return {'statusCode': 201, 'headers': headers, 'body': json.dumps({"message": "Successfully saved!"})}

    except Exception as e:
        return {'statusCode': 500, 'headers': headers, 'body': json.dumps({"error": str(e)})}