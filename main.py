
from product_search import load_products
from llm import ask_llm

def main():

    products = load_products()

    print("================================")
    print(" LOCAL PRODUCT ASSISTANT")
    print("================================")

    while True:

        question = input("\nAsk a product question (or exit): ")

        if question.lower() in ["exit", "quit"]:
            break

        answer = ask_llm(question, products)

        print("\nAssistant:")
        print(answer)


if __name__ == "__main__":
    main()
