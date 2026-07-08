CREATE DATABASE document_db;
USE document_db;

CREATE TABLE documents (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    subject VARCHAR(100) NOT NULL,
    document_type VARCHAR(100) NOT NULL,
    file_url VARCHAR(500) NOT NULL
);

INSERT INTO documents (title, subject, document_type, file_url)
VALUES
('Giáo trình Python cơ bản', 'Lập trình Python', 'Giáo trình', 'https://example.com/docs/python-basic.pdf'),
('Đề thi SQL 2025', 'Cơ sở dữ liệu', 'Đề thi', 'https://example.com/docs/sql-exam-2025.pdf'),
('Bài giảng FastAPI', 'Lập trình Web', 'Slide', 'https://example.com/docs/fastapi-slides.pdf'),
('Hướng dẫn SQLAlchemy ORM', 'Lập trình Python', 'Tài liệu', 'https://example.com/docs/sqlalchemy.pdf'),
('Đề cương Ôn tập OOP', 'Lập trình hướng đối tượng', 'Đề cương', 'https://example.com/docs/oop-outline.pdf');