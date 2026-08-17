from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine, AsyncEngine, AsyncSession, async_sessionmaker
import asyncio

from app.conf.app_config import DBConfig, app_config


class MySQLClientManager:
    def __init__(self, config: DBConfig):
        self.engine: AsyncEngine | None = None
        self.session_factory = None
        self.config = config

    def _get_url(self):
        return f"mysql+asyncmy://{self.config.user}:{self.config.password}@{self.config.host}:{self.config.port}/{self.config.database}?charset=utf8mb4"

    def init(self):
        self.engine = create_async_engine(self._get_url(),pool_size=10,pool_pre_ping=True)
        self.session_factory = async_sessionmaker(self.engine,autoflush = True, expire_on_commit = False)

    async def close(self):
         await self.engine.dispose()

meta_mysql_client_manager = MySQLClientManager(app_config.db_meta)
dw_mysql_client_manager = MySQLClientManager(app_config.db_dw)


if __name__ == '__main__':
    dw_mysql_client_manager.init()
    # engine = dw_mysql_client_manager.engine

    async def test():
        # async with AsyncSession(engine,autoflush = True, expire_on_commit = False) as session:
        async with dw_mysql_client_manager.session_factory() as session:
            sql = "select * from fact_order Limit 10"
            result = await session.execute(text(sql))

            #rows = result.fetchall()  只能通过索引访问，下面的只能通过字段名访问
            # 通过mappings映射访问，可以用key来访问，.mappings() 是一个结果集修饰符。
            # 它会将 Result 转换为 MappingResult 对象，从而让返回的每一行变成
            # RowMapping 对象
            rows = result.mappings().fetchall()

            print(rows)
            print(type(rows))
            print(type(rows[0]))
            #print(rows[0][0])
            print(rows[0]['order_id'])

    asyncio.run(test())
        

