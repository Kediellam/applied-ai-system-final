import logging
from src.agent import run_agent

logging.basicConfig(filename="system.log", level=logging.INFO)

def main():
    user_input = input("Enter your question: ")

    try:
        result = run_agent(user_input)

        logging.info(f"Input: {user_input}")
        logging.info(f"Output: {result}")

        print("\n--- RESULT ---")
        print(result)

    except Exception as e:
        logging.error(f"Error: {str(e)}")
        print("Something went wrong.")

if __name__ == "__main__":
    main()