from unittest.mock import patch
import numpy as np
import pytest
from app.embeddings import embed

def test_empty_batch():
    assert embed([]) == []

@patch("app.embeddings.get_model")
def test_embedding_shape(model):
    model.return_value.encode.return_value = np.ones((2, 384))
    assert len(embed(["one", "two"])[0]) == 384

@patch("app.embeddings.get_model")
def test_wrong_dimension(model):
    model.return_value.encode.return_value = np.ones((1, 3))
    with pytest.raises(RuntimeError):
        embed(["one"])
