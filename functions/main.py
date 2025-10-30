from dotenv import load_dotenv
import os
from openai import OpenAI
from firebase_functions import https_fn
from firebase_admin import initialize_app
import json

initialize_app()
load_dotenv()
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY environment variable is not set")

client = OpenAI(api_key=OPENAI_API_KEY)

@https_fn.on_request()
def on_request_example(req: https_fn.Request) -> https_fn.Response:
    # Get the conversation history from the request body
    try:
        conversation_history = json.loads(req.data.decode('utf-8'))
    except ValueError:
        return https_fn.Response("error: invalid request body; couldn't load json", status_code=400)

    if conversation_history:
        messages = conversation_history

        completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages
        )
        result = completion.choices[0].message.content
        return https_fn.Response(result)
    else:
        # Return an error message if no conversation history is provided
        return https_fn.Response("error: no conversation history included", status_code=400)