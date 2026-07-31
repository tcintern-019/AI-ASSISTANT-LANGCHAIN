"""
Simple AI Assistant using LangChain.

Covers:
  - Chat Models (ChatOpenAI)
  - Prompt Templates (ChatPromptTemplate)
  - Invoking a Model (chain.invoke)
  - Basic LangChain Workflow (LCEL pipe chain)
"""

import os
import sys

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI


def create_assistant_chain():
    """Build the LangChain workflow: Prompt Template -> Chat Model -> Output Parser."""

    # 1. Chat Model — the LLM that generates responses
    chat_model = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.7,
    )

    # 2. Prompt Template — reusable template with a {user_input} placeholder
    prompt_template = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful AI assistant. Answer clearly and concisely."),
        ("human", "{user_input}"),
    ])

    # 3. Output Parser — extracts plain text from the model's response
    output_parser = StrOutputParser()

    # 4. Basic LangChain Workflow (LCEL) — pipe components together
    chain = prompt_template | chat_model | output_parser

    return chain


def get_ai_response(chain, user_input: str) -> str:
    """Send user input through the chain and return the AI response."""

    # 5. Invoking a Model — pass variables that match the template placeholders
    response = chain.invoke({"user_input": user_input})
    return response


def main():
    load_dotenv()

    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY is not set.")
        print("Copy .env.example to .env and add your OpenAI API key.")
        sys.exit(1)

    chain = create_assistant_chain()

    print("=" * 50)
    print("  Simple AI Assistant (LangChain)")
    print("  Type your question and press Enter.")
    print("  Type 'quit' or 'exit' to stop.")
    print("=" * 50)
    print()

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_input:
            continue

        if user_input.lower() in ("quit", "exit"):
            print("Goodbye!")
            break

        print("\nAssistant: ", end="", flush=True)
        try:
            response = get_ai_response(chain, user_input)
            print(response)
        except Exception as exc:
            print(f"Error: {exc}")
        print()


if __name__ == "__main__":
    main()
