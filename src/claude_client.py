import anthropic

client = anthropic.Anthropic()
resp = client.messages.create(model="claude-3-5-sonnet-20241022", max_tokens=64, messages=[{"role": "user", "content": "hi"}])
print(resp)
# run 1a33492d-4f31-40ad-8e2a-7bfb60cc8b4d
