import yaml
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langgraph.runtime import Runtime

from app.agent.context import DataAgentContext
from app.agent.llm import llm
from app.agent.state import DataAgentState
from app.prompt.prompt_loader import load_prompt
from app.core.log import logger

async def correct_sql(state:DataAgentState,runtime:Runtime[DataAgentContext]):
    writer = runtime.stream_writer
    writer({"type": "progress","step": "校正SQL","status": "running"})

    try:
        sql = state["sql"]
        error = state["error"]
        table_infos = state["table_infos"]
        metric_infos = state["metric_infos"]
        db_info = state["db_info"]
        date_info = state["date_info"]
        query = state["query"]

        prompt = PromptTemplate(template=load_prompt("correct_sql"),
                                input_variables=["query", "table_infos", "metric_infos", "db_info", "date_info","error","sql"])
        output_parser = StrOutputParser()
        chain = prompt | llm | output_parser

        result = await chain.ainvoke({"query": query,
                              "table_infos": yaml.dump(table_infos, allow_unicode=True,sort_keys=False),
                              "metric_infos": yaml.dump(metric_infos, allow_unicode=True,sort_keys=False),
                              "db_info": yaml.dump(db_info, allow_unicode=True,sort_keys=False),
                              "date_info": yaml.dump(date_info, allow_unicode=True,sort_keys=False),
                              "error": error,
                              "sql": sql})
        logger.info(f"校正后的SQL语句: {result}")

        writer({"type": "progress","step": "校正SQL","status": "success"})

        return {"sql": result}

    except Exception as e:
        logger.error(f"校正SQL失败: {e}")
        writer({"type": "progress","step": "校正SQL","status": "error"})
        raise


