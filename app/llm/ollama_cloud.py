import os

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, AIMessageChunk
from langchain_core.outputs import (
    ChatGeneration,
    ChatGenerationChunk,
    ChatResult,
)
from langchain_core.runnables import RunnableLambda
from ollama import Client


class OllamaCloudChat(BaseChatModel):
    model_name: str

    @property
    def _llm_type(self):
        return "ollama-cloud"

    @property
    def client(self):
        return Client(
            host="https://ollama.com",
            headers={"Authorization": f"Bearer {os.getenv('OLLAMA_API_KEY')}"},
        )

    # Convert LangChain messages into Ollama format
    def ollama_messages(self, messages):

        return [
            {
                "role": "user",
                "content": msg.content,
            }
            for msg in messages
        ]

    # Normal response
    def _generate(
        self,
        messages,
        stop=None,
        run_manager=None,
        **kwargs,
    ):

        response = self.client.chat(
            model=self.model_name,
            messages=self.ollama_messages(messages),
            **kwargs,
        )

        content = response.message.content

        return ChatResult(generations=[ChatGeneration(message=AIMessage(content=content))])

    # Streaming response
    def _stream(
        self,
        messages,
        stop=None,
        run_manager=None,
        **kwargs,
    ):

        response = self.client.chat(
            model=self.model_name,
            messages=self.ollama_messages(messages),
            stream=True,
        )

        for chunk in response:
            text = chunk.message.content

            if not text:
                continue

            yield ChatGenerationChunk(message=AIMessageChunk(content=text))

    # Convert prompt value into plain text
    def plain_text_val(self, messages):

        if hasattr(messages, "to_messages"):
            return "\n".join(msg.content for msg in messages.to_messages())

        if hasattr(messages, "to_string"):
            return messages.to_string()

        return str(messages)

    # Structured JSON output
    def structured_output_json(self, schema):

        from langchain_core.output_parsers import JsonOutputParser

        parser = JsonOutputParser(pydantic_object=schema)

        format_instruction = parser.get_format_instructions()

        def invoke_structured(messages):

            text = self.plain_text_val(messages)

            response = self.client.chat(
                model=self.model_name,
                messages=[
                    {
                        "role": "user",
                        "content": (f"{text}\n\n{format_instruction}"),
                    }
                ],
                format="json",
            )

            return schema.model_validate_json(response.message.content)

        return RunnableLambda(invoke_structured)
