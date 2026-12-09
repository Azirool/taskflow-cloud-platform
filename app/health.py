from sqlalchemy import text
from sqlalchemy.orm import Session

def check_database_health(db: Session) -> None:
	db.execute(text("SELECT 1"))
