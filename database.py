from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker


engine = create_engine(
    "postgresql+psycopg://app_user:strong_password@localhost:5432/app_db",
    echo=True, 
    pool_pre_ping=True
    )

with engine.connect() as conn:
    result = conn.execute(text("select 'Hello'"))
    print(result.all())

##Create a SessionLocal class for database sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)