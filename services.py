from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from schemas import CreateDocument, UpdateDocument
from models import DocumentModel


def get_all(db: Session):
    documents = db.query(DocumentModel).all()
    return documents

def create_document_services(db: Session, document: CreateDocument):
    new_document = DocumentModel(**document.model_dump())
    db.add(new_document)
    db.commit()
    db.refresh(new_document)
    return new_document

def delete_document_services(db: Session, document_id: int):
    document = db.get(DocumentModel, document_id)

    if not document:
        raise HTTPException(status_code=404, detail="Tài liệu học tập không tồn tại trong hệ thống")

    deleted_document = document
    db.delete(document)
    db.commit()
    return deleted_document