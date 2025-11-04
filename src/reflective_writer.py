import argparse
import os
import sys

try:
    import openai
except ImportError:
    openai = None

def llm_call(system_prompt: str, user_prompt: str, max_tokens: int = 600) -> str:
    if not openai:
        return "[Mocked LLM Output: Please install openai and set OPENAI_API_KEY]"
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "[Mocked LLM Output: OPENAI_API_KEY not set]"

    openai.api_key = api_key
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            max_tokens=max_tokens
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"AI Error: {str(e)}"

def generate_draft(prompt: str) -> str:
    sys_prompt = "You are a creative writer. Write a short, engaging story (1-2 paragraphs) based on the user's prompt."
    return llm_call(sys_prompt, prompt)

def critique_draft(prompt: str, draft: str) -> str:
    sys_prompt = "You are a harsh literary critic. Analyze the draft for pacing, tone, clarity, and adherence to the prompt. Point out specific flaws and provide actionable advice for improvement. Keep it concise (3-4 bullet points)."
    user_prompt = f"Original Prompt: {prompt}\n\nDraft:\n{draft}\n\nCritique this draft."
    return llm_call(sys_prompt, user_prompt)

def rewrite_draft(prompt: str, draft: str, critique: str) -> str:
    sys_prompt = "You are a creative writer who embraces feedback. Rewrite the draft completely, specifically addressing the critic's feedback while maintaining the original prompt's spirit."
    user_prompt = f"Original Prompt: {prompt}\n\nOriginal Draft:\n{draft}\n\nCritic's Feedback:\n{critique}\n\nPlease write the Final Version."
    return llm_call(sys_prompt, user_prompt)

def main():
    parser = argparse.ArgumentParser(description="Self-Reflective Writing Agent")
    parser.add_argument("--prompt", type=str, required=True, help="Creative prompt for the story")
    args = parser.parse_args()

    print(f"[*] Goal: '{args.prompt}'\n")
    
    print("[*] Generating V1 Draft...")
    draft = generate_draft(args.prompt)
    
    print("==================== V1 DRAFT ====================")
    print(draft)
    print("==================================================\n")
    
    print("[*] Critic is analyzing V1 Draft...")
    critique = critique_draft(args.prompt, draft)
    
    print("==================== CRITIQUE ====================")
    print(critique)
    print("==================================================\n")
    
    print("[*] Author is rewriting based on feedback (V2)...")
    final_version = rewrite_draft(args.prompt, draft, critique)
    
    print("================== FINAL VERSION =================")
    print(final_version)
    print("==================================================\n")

if __name__ == "__main__":
    main()
