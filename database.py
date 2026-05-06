

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-1b0191dd1ad9424994bc3ea364fc8cac-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzgwNTU3NjgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRmYzYxLWNjMDEtNzQxNC1iMDM1LWQ5YzRkNjFkOTlhYyJdfSwicnciOnsibnMiOlsiMDE5ZGZjNjEtY2MwMS03NDE0LWIwMzUtZDljNGQ2MWQ5OWFjIl19fSwicmlkIjoiNzk5MTIzZmItZGJkMC00YmVmLTgzMDMtMDY5OTI4NGJmNTM3In0.vLMFYHx-4QdBUZl5_gpDk2Cva2PzK5cgEktU-RDE1KzRSdZHA7EqljYiUpt-sCsNQiZzuO3Clrum37Y-zhzrDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

