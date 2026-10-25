from openai import OpenAI

client = OpenAI(api_key="sk-test")

def summarize(text):
    return client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": text}],
    )

# touched by a real push
fxcbcx
# second push
sdfbdf
# third

# with events on
