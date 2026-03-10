import asyncio
from graph.marketing_graph import marketing_graph


async def main():

    result = await marketing_graph.ainvoke({
        "user_prompt": "Quiero vender más servicios de creación de tiendas online"
    })

    print(result)


asyncio.run(main())