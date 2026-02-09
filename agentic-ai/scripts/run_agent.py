from agent.agent import run_agent


def main():
    print("Agent running (type 'exit' to quit)\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            break

        response = run_agent(user_input)
        print("Agent:", response)


if __name__ == "__main__":
    main()
