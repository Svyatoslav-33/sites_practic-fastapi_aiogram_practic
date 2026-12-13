import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from app.database import Base
from app.main import app
from app.models.product import Product
from app.repositories.product_repository import ProductRepository


@pytest_asyncio.fixture
async def session():
    engine = create_async_engine("sqlite+aiosqlite:///:memory:")
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

    session_factory = async_sessionmaker(engine, expire_on_commit=False)
    async with session_factory() as db_session:
        yield db_session

    await engine.dispose()


@pytest.mark.asyncio
async def test_product_repository_lists_and_gets_products(session):
    product = Product(name="Notebook", price=12.5, stock=4)
    session.add(product)
    await session.commit()

    repository = ProductRepository(session)

    assert await repository.get_all() == [product]
    assert await repository.get_by_id(product.id) == product
    assert await repository.get_by_id(-1) is None


@pytest.mark.asyncio
async def test_shop_products_route_is_registered_and_served():
    async with app.router.lifespan_context(app):
        async with AsyncClient(
            transport=ASGITransport(app=app),
            base_url="http://test",
        ) as client:
            response = await client.get("/api/v1/shop/products")

    assert response.status_code == 200
    assert response.json() == []
