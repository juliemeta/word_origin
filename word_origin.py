import requests

word = input("Please type any word that comes to your mind, and I will tell you which language the word originated from! ")

api_key = "c2t7ea4432f52e0o6d402fd54c5bc269"
context = "You are a linguistic expert"
prompt = f"Which language does the word {word} origin from? Please provide a short answer of maximum one sentence, include the meaning of the word and insert an appropriate emoji at the end"
api_url = f"https://api.shecodes.io/ai/v1/generate?prompt={prompt}&context={context}&key={api_key}"

response = requests.get(api_url)
word_origin = response.json()

print(word_origin['answer'])
