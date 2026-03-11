"""Microsoft Agent Framework singleton — AzureOpenAIChatClient + Agent.

Reads configuration from environment variables (loaded by settings.py at
import time via python-dotenv):

  AZURE_OPENAI_ENDPOINT             - Azure OpenAI resource URL
  AZURE_OPENAI_API_KEY              - API key
  AZURE_OPENAI_API_VERSION          - e.g. 2024-06-01
  AZURE_OPENAI_CHAT_DEPLOYMENT_NAME - chat model deployment name

The module exposes two singletons used by the agent runtime:
  af_agent     - the configured Agent instance
  rag_provider - the RagContextProvider instance (shared so the runtime
                 can pre-load results before each agent.run() call)

This is the file that PROVES Microsoft Agent Framework SDK usage:
- Imports from agent_framework
- Creates AzureOpenAIChatClient
- Creates an Agent via .as_agent()
- Wires RagContextProvider as a context_provider

NO-HISTORY DESIGN:
  This version intentionally does NOT include InMemoryHistoryProvider or
  any other history/memory provider. Each /chat request is a standalone
  single-turn interaction. The agent receives only the current question
  plus retrieved context — no conversation history is carried over.
  History/memory can be added in a future version by wiring a provider here.
"""

from agent_framework.azure import AzureOpenAIChatClient

from app.agent_runtime.context_provider import RagContextProvider
from app.llm.prompt_builder import SYSTEM_PROMPT

# Shared provider instance — the runtime calls rag_provider.store_results()
# before agent.run() so the provider can inject the pre-fetched chunks.
rag_provider = RagContextProvider()

# AzureOpenAIChatClient reads AZURE_OPENAI_ENDPOINT, AZURE_OPENAI_API_KEY,
# AZURE_OPENAI_API_VERSION, and AZURE_OPENAI_CHAT_DEPLOYMENT_NAME from env.
_client = AzureOpenAIChatClient()

af_agent = _client.as_agent(
    name="TechnicalManualAgent",
    instructions=SYSTEM_PROMPT,
    context_providers=[
        # RagContextProvider injects the pre-retrieved Azure AI Search chunks
        # as additional instructions before every LLM call.
        # This is the ONLY context provider for this no-history version.
        # To add multi-turn memory later, wire InMemoryHistoryProvider (or a
        # persistent variant) here alongside the rag_provider.
        rag_provider,
    ],
)
