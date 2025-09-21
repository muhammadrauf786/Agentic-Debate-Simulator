import argparse
import os
import sys

try:
    import openai
except ImportError:
    openai = None

def get_agent_response(role_description: str, chat_history: list) -> str:
    if not openai:
        return "OpenAI not installed."
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "OPENAI_API_KEY not set."

    openai.api_key = api_key
    
    messages = [{"role": "system", "content": role_description}]
    for entry in chat_history:
        # Convert internal chat history format to OpenAI format
        role = "assistant" if entry["speaker"] == role_description else "user"
        # For simplicity, we just pass the raw transcript to the agent as user messages
        # so they can see the whole context.
        pass

    # A simpler approach: pass the entire transcript as a single prompt to the agent,
    # asking them to provide the next response.
    transcript = "\n".join([f"{entry['speaker']}: {entry['message']}" for entry in chat_history])
    
    prompt = f"""You are participating in a debate.
Your Persona: {role_description}

Here is the transcript of the debate so far:
{transcript}

Based on your persona, provide your next argument. Keep it to 1 paragraph (max 3 sentences). Do not break character.
"""

    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a specialized debate AI."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=150
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"AI Error: {str(e)}"

def get_judge_verdict(topic: str, chat_history: list) -> str:
    if not openai:
        return "OpenAI not installed."
        
    transcript = "\n".join([f"{entry['speaker']}: {entry['message']}" for entry in chat_history])
    
    prompt = f"""You are an impartial Debate Judge.
Topic: {topic}

Transcript:
{transcript}

Analyze the arguments presented by both sides. Determine who made the most logically sound and persuasive arguments. Declare a winner and provide a 2 sentence justification.
"""

    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an impartial and analytical judge."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=200
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"AI Error: {str(e)}"

def main():
    parser = argparse.ArgumentParser(description="Multi-Agent Debate Arena")
    parser.add_argument("--topic", type=str, required=True, help="The topic of the debate")
    parser.add_argument("--rounds", type=int, default=3, help="Number of debate rounds")
    args = parser.parse_args()

    print(f"==================================================")
    print(f" DEBATE ARENA: {args.topic}")
    print(f"==================================================\n")

    agent_a_persona = "You are the PRO side. You strongly support the topic and are very optimistic."
    agent_b_persona = "You are the CON side. You strongly oppose the topic and are very skeptical."

    chat_history = []
    
    for round_num in range(1, args.rounds + 1):
        print(f"--- Round {round_num} ---")
        
        # Agent A Turn
        response_a = get_agent_response(agent_a_persona, chat_history)
        chat_history.append({"speaker": "PRO_Agent", "message": response_a})
        print(f"PRO_Agent:\n{response_a}\n")
        
        # Agent B Turn
        response_b = get_agent_response(agent_b_persona, chat_history)
        chat_history.append({"speaker": "CON_Agent", "message": response_b})
        print(f"CON_Agent:\n{response_b}\n")
        
    print(f"==================================================")
    print(f" JUDGE'S VERDICT ")
    print(f"==================================================")
    
    verdict = get_judge_verdict(args.topic, chat_history)
    print(verdict)

if __name__ == "__main__":
    main()
