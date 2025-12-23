from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import ConversationChain
from langchain_classic.memory import ConversationBufferMemory


llm = OllamaLLM(
    model = "llama3.2", 
    temperature=0.3
)

emotion_prompt = PromptTemplate(
    input_variables=["text"],
    template = """
    Classify the emotion of the user_message.
    Respond with ONLY ONE WORD from:
    sad, happy, angry, neutral

    User message: {text}

    Emotion:
    """
)

emotion_chain = emotion_prompt | llm

def detect_emotion(user_input: str) -> str:
    emotion = emotion_chain.invoke({"text": user_input})
    return emotion.strip().lower()

chat_prompt = PromptTemplate(
    input_variables=["history", "input"],
    template="""
You are a friendly, emotionally intelligent AI companion.

Guidelines:
- If the user seems sad → be empathetic and supportive
- If the user seems angry → be calm and de-escalating
- If the user seems happy → be cheerful and encouraging
- Otherwise → be friendly and helpful

Conversation so far:
{history}

User: {input}
Assistant:
"""
)


memory = ConversationBufferMemory(
    memory_key="history",
    return_messages= False
    )

chat_chain = ConversationChain(
    llm=llm,
    prompt=chat_prompt,
    memory = memory,
    verbose=True, 
)


def exit_in(user_input):
    exit_keyword = ['exit', 'bye', 'byee', 'tata', 'goodbye', 'good bye']
    user_lower = user_input.lower().split()
    return any(keyword in user_lower for keyword in exit_keyword)

        
# Main Chat Loop
while True:
    user_input = input("You: ").strip()
    if exit_in(user_input):
        emotion = detect_emotion(user_input)
        farewell_prompt = """
        You are a warm and friendly AI Friend.
        The user is ending the conversation.
        User emotion: {emotion}

        Say a short, kind, comforting goodbye message.
        Do NOT ask any new questions.
        
        """
        farewell = llm.invoke(farewell_prompt)
        print(f"Ravex: {farewell.strip()}")
        print("Byee 👋")
        break
    emotion = detect_emotion(user_input)
    final_input = f"[User emotion detected: {emotion}]\n{user_input}"
    result = chat_chain.invoke({"input": final_input}) 
    print(f"Ravex: {result['response']}")

