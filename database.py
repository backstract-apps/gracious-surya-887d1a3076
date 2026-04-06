

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-d087542d27244a629cacb51ff2202e98-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU0NjM0MDYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ2MWRkLTdjMDEtN2I0Ny1iZDY1LWY0NTgyYjBkOTY0NyJdfSwicnciOnsibnMiOlsiMDE5ZDYxZGQtN2MwMS03YjQ3LWJkNjUtZjQ1ODJiMGQ5NjQ3Il19fSwicmlkIjoiN2ZiNWMzMDUtYjVmMC00NjYyLWIwOWQtYTAxZDU4ZGQ1OTAxIn0.vL3u7KGqQWhngwvak5APz6juVGLofluHFtcG3j9VVu_cLNEsAepH1jPxrrHedcfUfXEma4hOBLUpSmC8ipRxAA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

