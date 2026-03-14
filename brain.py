from openai import OpenAI

client = OpenAI()


def ask_ai(question):
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": question}],
            max_tokens=150
        )

        answer = response.choices[0].message.content.strip()
        return answer

    except Exception as e:
        print("[AI error]", e)
        return "I am having trouble accessing my brain right now."
        return "I am having trouble accessing my brain right now."


def search_wikipedia(query):
    try:
        result = wikipedia.summary(query, sentences=2)
        return result

    except:
        return "I could not find information."