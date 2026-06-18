from src.retrieval.retriever import retrieve
from src.llm.prompt import PROMPT
from src.llm.llm_client import llm
import dotenv
dotenv.load_dotenv()

def ask_question(question):

    docs = retrieve(question)

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = PROMPT.format(
        context=context,
        question=question
    )

    response = llm.invoke(prompt)

    return response.content