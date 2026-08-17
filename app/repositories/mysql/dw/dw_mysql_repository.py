from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession


class DWMySQLRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_column_type(self, table_name) -> dict[str, str]:
        sql = f"show columns from {table_name}"
        result = await self.session.execute(text(sql))
        result_dict = result.mappings().fetchall()
        #原本输出[{'Field': 'order_id', 'Type': 'varchar(30)', 'Null': 'NO', 'Key': 'PRI', 'Default': None, 'Extra': 'auto_increment'}, {'Field': 'column_id', 'Type': 'varchar(30)', 'Null': 'NO', 'Key': 'PRI', 'Default': None, 'Extra': auto_increment}]

        #期望输出{order_id:varchar(30),column_id:varchar(30)}
        # 采用列表推导式与字典推导式
        return {row['Field']: row['Type'] for row in result_dict}

    async def get_column_values(self, table_name, column_name, limit=10):
        sql = f"select distinct {column_name} from {table_name} limit {limit}"
        result = await self.session.execute(text(sql))
        return [row[0] for row in result.fetchall()]  #compl

    async def get_db_info(self):
        sql = "select version()"
        result = await self.session.execute(text(sql))
        # scalar(): 返回结果集（只有一个元素）中的元素,scalars()返回一列（只有一列）
        version = result.scalar()
        dialect = self.session.bind.dialect.name
        return {"version": version, "dialect": dialect}

    async def validate(self, sql:str):
        sql=f"explain {sql}"
        await self.session.execute(text(sql))

    async def run(self, sql:str)->list[dict]:
        result = await self.session.execute(text(sql))
        return [dict(row) for row in result.mappings().fetchall()]
