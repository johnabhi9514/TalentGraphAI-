import uuid
from src.graph.builder import graph

# -----------------------------
# Persistent conversation history
# -----------------------------

messages = []

# Required for LangGraph memory/checkpointer
thread_id = str(uuid.uuid4())

# CRITICAL: Track document availability
document_available = False


print("🤖 Multi-Agent RAG Chatbot CLI")
print("Type 'exit' to quit")
print("Type 'doc_loaded' to simulate document upload\n")


while True:

    try:

        # -----------------------------
        # User input
        # -----------------------------

        user = input("You: ").strip()


        # Exit condition
        if user.lower() in ["exit", "quit"]:

            print("Goodbye!")
            break


        # Simulate document upload (CLI only)
        if user.lower() == "doc_loaded":

            document_available = True

            print("✅ Document marked as available for RAG")

            continue


        # -----------------------------
        # Save user message
        # -----------------------------

        messages.append(
            {
                "role": "user",
                "content": user
            }
        )


        # -----------------------------
        # Invoke LangGraph
        # -----------------------------

        result = graph.invoke(

            {

                "user_input": user,

                "messages": messages,

                "documents": [],

                # CRITICAL FIX
                "document_available": document_available,

                "next_agent": "",

                "response": "",

                "source": None

            },

            config={

                "configurable": {

                    "thread_id": thread_id

                }

            }

        )


        response = result.get(
            "response",
            "No response generated."
        )


        print("Bot:", response)


        # -----------------------------
        # Save assistant response
        # -----------------------------

        messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )


    except KeyboardInterrupt:

        print("\nSession ended.")

        break


    except Exception as e:

        print(f"Error: {str(e)}")