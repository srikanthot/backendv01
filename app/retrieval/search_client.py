"""Azure AI Search client wrapper.

Provides a configured SearchClient instance and query embedding generation.
Isolates all Azure SDK authentication and client construction so the rest
of the retrieval layer works with clean abstractions.
"""

import logging

from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from openai import AzureOpenAI

from app.config.settings import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_API_VERSION,
    AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT,
    AZURE_OPENAI_ENDPOINT,
    AZURE_SEARCH_API_KEY,
    AZURE_SEARCH_ENDPOINT,
    AZURE_SEARCH_INDEX,
)

logger = logging.getLogger(__name__)


def get_search_client() -> SearchClient:
    """Return a configured Azure AI Search client.

    Reads endpoint, index name, and API key from settings.
    """
    return SearchClient(
        endpoint=AZURE_SEARCH_ENDPOINT,
        index_name=AZURE_SEARCH_INDEX,
        credential=AzureKeyCredential(AZURE_SEARCH_API_KEY),
    )


def generate_query_embedding(text: str) -> list[float]:
    """Generate an embedding vector for the given query text.

    Uses the Azure OpenAI embeddings deployment configured in settings.
    The vector dimensionality matches whatever model is deployed.

    Parameters
    ----------
    text:
        The query string to embed. Typically the user's original question
        (not the distilled keyword version).

    Returns
    -------
    list[float]
        Embedding vector from the configured embeddings deployment.

    Raises
    ------
    openai.OpenAIError
        Propagated to the caller for handling.
    """
    client = AzureOpenAI(
        azure_endpoint=AZURE_OPENAI_ENDPOINT,
        api_key=AZURE_OPENAI_API_KEY,
        api_version=AZURE_OPENAI_API_VERSION,
    )

    response = client.embeddings.create(
        model=AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT,
        input=text,
    )

    return response.data[0].embedding
