from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import get_db
from services import get_all, create_document_services, delete_document_services
from schemas import CreateDocument

app = FastAPI()


@app.get("/documents")
def get_documents(db: Session = Depends(get_db)):
    documents = get_all(db)
    return {"message": "Lấy thành công tất cả tài liệu học tập", "data": documents}


@app.post("/documents", status_code=201)
def create_document(document: CreateDocument, db: Session = Depends(get_db)):
    new_document = create_document_services(db, document)
    return {"message": "Thêm tài liệu thành công", "data": new_document}


@app.delete("/documents/{document_id}")
def delete_document(document_id: int, db: Session = Depends(get_db)):
    deleted_document = delete_document_services(db, document_id)
    return {"message": "Xóa thành công", "data": deleted_document}