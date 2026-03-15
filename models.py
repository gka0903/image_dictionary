from sqlalchemy import Column, Integer, String, ForeignKey, Text
from database import Base

class Word(Base):
    __tablename__ = "words"

    id = Column(Integer, primary_key=True, index=True)
    word = Column(String(50), unique=True, index=True)
    definition = Column(Text)
    etymology = Column(Text)

class WordImage(Base):
    __tablename__ = "word_images"

    id = Column(Integer, primary_key=True, index=True)
    word_id = Column(Integer, ForeignKey("words.id"))
    image_name = Column(String(255))  # 예: apple.webp