def retrieve_context(vector_store, question):

    results = vector_store.similarity_search(
        question,
        k=3,
    )

    context = ""

    for document in results:
        context += document.page_content + "\n\n"

    return context