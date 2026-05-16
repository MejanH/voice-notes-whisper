import whisper
from ollama import chat
from ollama import ChatResponse


def main():
    model = whisper.load_model("turbo")

    result = model.transcribe("assets/audio2.aac")
    transcribed_text = result["text"]
    print(f"Language: {result['language']}")
    print(f"Original Text:\n{transcribed_text}")

    improved_text = chat_ollama(transcribed_text)
    print(f"Improved Text:\n{improved_text}")


def chat_ollama(transcribed_text: str):
    response: ChatResponse = chat(
        model="gemma4:latest",
        think=False,
        keep_alive=0,  # Unloads the model immediately after responding
        messages=[
            {
                "role": "user",
                "content": "This is an audio transcription, it will have mistakes, stutters, and other disfluent speech. Correct and improve it, return only the improved text: "
                + transcribed_text,
            },
        ],
    )
    message = response["message"]["content"]
    return message


if __name__ == "__main__":
    main()
