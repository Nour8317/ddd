import os
from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from domains.langchain.schemas.query import QueryRequest, QueryResponse 
from langchain_openai import ChatOpenAI
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain_community.agent_toolkits.sql.base import create_sql_agent
from langchain_community.utilities import SQLDatabase
from core.database import engine  

router = APIRouter()


# db = SQLDatabase(engine)

# llm = ChatOpenAI(
#     model="deepseek/deepseek-chat-v3.1:free",
#     temperature=0,
#     api_key=os.getenv("OPENROUTER_API_KEY"),
#     base_url="https://openrouter.ai/api/v1"
# )

# toolkit = SQLDatabaseToolkit(db=db, llm=llm)
# agent_executor = create_sql_agent(
#     llm=llm,
#     toolkit=toolkit,
#     verbose=True,
#     handle_parsing_errors=True  
# )

# @router.post(
#     "/query", 
#     summary="Ask the Chatbot a question",
#     operation_id="chatbot_query"
# )
# async def query_chatbot(request: QueryRequest):
#     try:
#         response = agent_executor.run(request.question)
#         return JSONResponse(content={"answer": response})
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))

