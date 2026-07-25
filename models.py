# database/models.py
# SQLAlchemy ORM models

from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, Float, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, sessionmaker
from datetime import datetime


Base = declarative_base()


class Chapter(Base):
    """Represents a generated chapter"""
    __tablename__ = 'chapters'
    
    id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    topic = Column(String(255), nullable=False)
    mode = Column(String(50), default='complete_topic')
    language = Column(String(10), default='en')
    status = Column(String(20), default='draft')  # draft, complete, archived
    sections_count = Column(Integer, default=0)
    safety_score = Column(Float, default=1.0)
    quality_score = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    sections = relationship("Section", back_populates="chapter", cascade="all, delete-orphan")
    facts = relationship("Fact", back_populates="chapter", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Chapter(id={self.id}, title='{self.title}', status='{self.status}')>"


class Section(Base):
    """Represents a chapter section"""
    __tablename__ = 'sections'
    
    id = Column(Integer, primary_key=True)
    chapter_id = Column(Integer, ForeignKey('chapters.id'), nullable=False)
    name = Column(String(100), nullable=False)
    content = Column(Text)
    status = Column(String(20), default='pending')  # pending, complete, failed
    word_count = Column(Integer, default=0)
    generation_time_ms = Column(Float, default=0.0)
    validation_score = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    chapter = relationship("Chapter", back_populates="sections")
    
    def __repr__(self):
        return f"<Section(id={self.id}, name='{self.name}', status='{self.status}')>"


class Fact(Base):
    """Represents an atomic fact"""
    __tablename__ = 'facts'
    
    id = Column(Integer, primary_key=True)
    chapter_id = Column(Integer, ForeignKey('chapters.id'), nullable=False)
    fact_id = Column(String(20), unique=True, nullable=False)  # F0001, F0002, etc.
    statement = Column(Text, nullable=False)
    source = Column(String(255))
    verified = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    chapter = relationship("Chapter", back_populates="facts")
    
    def __repr__(self):
        return f"<Fact(id='{self.fact_id}', verified={self.verified})>"


class SessionState(Base):
    """Represents a user session for continuation"""
    __tablename__ = 'sessions'
    
    id = Column(Integer, primary_key=True)
    session_id = Column(String(100), unique=True, nullable=False)
    topic = Column(String(255))
    current_section = Column(String(100))
    completed_sections = Column(Text)  # JSON list
    generated_content = Column(Text)  # JSON dict
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Session(session_id='{self.session_id}', topic='{self.topic}')>"


class GuidelineVersion(Base):
    """Tracks guideline versions"""
    __tablename__ = 'guideline_versions'
    
    id = Column(Integer, primary_key=True)
    guideline = Column(String(100), nullable=False)
    version = Column(String(50), nullable=False)
    effective_date = Column(DateTime)
    url = Column(String(500))
    notes = Column(Text)
    
    def __repr__(self):
        return f"<GuidelineVersion('{self.guideline}', '{self.version}')>"


# Database setup functions
def init_db(database_url: str = "sqlite:///al_kafi_al_wafi.db"):
    """Initialize database."""
    engine = create_engine(database_url)
    Base.metadata.create_all(engine)
    return engine


def get_session(engine):
    """Get database session."""
    Session = sessionmaker(bind=engine)
    return Session()
