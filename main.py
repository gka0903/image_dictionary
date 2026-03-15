from fastapi import FastAPI, Depends, HTTPException
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
import models, database
import uvicorn

app = FastAPI()

# 핵심: static 폴더를 /static 주소로 매핑
app.mount("/static", StaticFiles(directory="static"), name="static")

# 서버 시작 시 테이블 자동 생성
models.Base.metadata.create_all(bind=database.engine)


@app.get("/words/{word_text}")
def read_word(word_text: str, db: Session = Depends(database.get_db)):
    # 1. 단어 정보 조회
    word = db.query(models.Word).filter(models.Word.word == word_text).first()
    if not word:
        raise HTTPException(status_code=404, detail="Word not found")

    # 2. 연결된 이미지 정보 조회
    images = db.query(models.WordImage).filter(models.WordImage.word_id == word.id).all()

    # 3. 이미지 파일명을 전체 웹 주소(URL)로 변환
    image_urls = [f"http://localhost:8000/static/images/{img.image_name}" for img in images]

    return {
        "word": word.word,
        "definition": word.definition,
        "etymology": word.etymology,
        "images": image_urls
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)