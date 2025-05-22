from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain.tools import DuckDuckGoSearchRun

def generate_script(prompt, video_length, creativity, api_key):
    
    title_template = PromptTemplate(
        input_variables=["subject"],
        template="Please come up with a title for a youtube video on the {subject}(only one title). "
    )

    script_template  = PromptTemplate(
        input_variables=['title','duration','duckduckgo_search'],
        template = " Create a script foe a youtube video on TITLE:{title} of duration:{duration} minutes using this search data {duckduckgo_search},"
    )

    llm = ChatGroq(
        temperature=creativity,
        model_name="llama-3.1-8b-instant",
        groq_api_key=api_key
        )
    
    title_chain = LLMChain(llm=llm, prompt=title_template, verbose=True)
    script_chain = LLMChain(llm=llm, prompt=script_template, verbose=True)

    search = DuckDuckGoSearchRun()

    title = title_chain.run(prompt)

    search_result = search.run(prompt)
    script = script_chain.run(title=title, duration=video_length, duckduckgo_search=search_result)
    return search_result, title, script