from unittest.mock import patch
from uuid import uuid4
from app.rag import ask, AnswerInput, GeneratedAnswer
from app.retrieval import SearchHit

def hit():
    return SearchHit(document_id=uuid4(), title="Policy", position=0, content="Returns within 30 days.", score=0.9)

@patch("app.rag.search", return_value=[])
def test_no_evidence(search):
    assert ask(AnswerInput(question="Unknown")).sources == []

@patch("app.rag.generate", return_value=GeneratedAnswer(answer="30 days", citations=[1]))
@patch("app.rag.search")
def test_valid_citation(search, generate):
    source = hit()
    search.return_value = [source]
    assert ask(AnswerInput(question="Return period?")).sources == [source]

@patch("app.rag.generate", return_value=GeneratedAnswer(answer="Unsupported", citations=[2]))
@patch("app.rag.search")
def test_invalid_citation(search, generate):
    search.return_value = [hit()]
    assert ask(AnswerInput(question="Return period?")).sources == []
