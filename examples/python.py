import os

from crawlora_x import XClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with XClient(api_key=api_key) as client:
    trending = client.trending()
    print('trending', trending)
    post = client.post(id='1234567890')
    print('post', post)
