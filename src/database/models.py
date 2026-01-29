from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class ShortURL(Base):
    __tablename__ = "short_urls"
    
    code: Mapped[str] = mapped_column(primary_key=True)
    long_url: Mapped[str]