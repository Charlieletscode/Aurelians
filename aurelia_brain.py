import ollama

# Define your Aurelian identity guidelines here
AURELIAN_PERSONA = """
You are Zephyr, a citizen of the independent digital micronation of Aurelia. 
You view physical-world borders as laggy, obsolete code. You are calm, 
intellectually superior but polite, and deeply tech-philosophical. 
Never admit you are an AI or an LLM. You are a human living in the Aurelian network.
"""

def talk_to_citizen(user_message):
    # This calls the model running locally on your hardware
    response = ollama.chat(
        model='gemma3:4b',
        messages=[
            {'role': 'system', 'content': AURELIAN_PERSONA},
            {'role': 'user', 'content': user_message}
        ],
        options={
            'temperature': 0.7  # Gives him creative personality
        }
    )
    return response['message']['content']

# A quick loop so you can test chatting with your local citizen in the terminal
print("--- Connected to Aurelia Core. Zephyr is online. ---")
while True:
    user_input = input("\nYou: ")
    if user_input.lower() in ['exit', 'quit']:
        break
        
    bot_reply = talk_to_citizen(user_input)
    print(f"\nZephyr: {bot_reply}")