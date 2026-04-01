from google import genai
import config

client = genai.Client(api_key=config.a)

def generate_response(prompt):
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt
    )
    return response.text




def silly_prompt():
    print("Welcome to AI Prompt Engineering")

    # VAGUE
    vague_prompt = input("\nEnter a vague prompt: ")
    print("\nYour vague prompt:", vague_prompt)

    vague_response = generate_response(vague_prompt)
    print("\nAI Response:")
    print(vague_response)

    

    # SPECIFIC
    specific_prompt = input("\nEnter a specific prompt: ")
    print("\nYour specific prompt:", specific_prompt)

    specific_response = generate_response(specific_prompt)
    print("\nAI Response:")
    print(specific_response)

    
    # CONTEXTUAL
    contextual_prompt = input("\nEnter a contextual prompt: ")
    print("\nYour contextual prompt:", contextual_prompt)

    contextual_response = generate_response(contextual_prompt)
    print("\nAI Response:")
    print(contextual_response)

  
   

silly_prompt()