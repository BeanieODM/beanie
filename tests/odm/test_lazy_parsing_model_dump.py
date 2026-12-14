from bson import ObjectId
from pydantic import BaseModel

from beanie import Document


class SubDocument(BaseModel):
    something: str


class LazyDocument(Document):
    name: str
    sub: SubDocument


def make_lazy_document() -> LazyDocument:
    return LazyDocument.lazy_parse(
        {
            "_id": ObjectId(),
            "name": "example",
            "sub": {"something": "value"},
        },
        {"_id"},
    )


def test_model_dump_parses_lazy_fields():
    document = make_lazy_document()

    dumped = document.model_dump()

    assert dumped["name"] == "example"
    assert dumped["sub"] == {"something": "value"}


def test_model_dump_exclude_parses_lazy_fields():
    document = make_lazy_document()

    dumped = document.model_dump(exclude={"name": True})

    assert "name" not in dumped
    assert dumped["sub"] == {"something": "value"}


def test_model_dump_json_parses_lazy_fields():
    document = make_lazy_document()

    dumped = document.model_dump_json(exclude={"name": True})

    assert '"name"' not in dumped
    assert '"something":"value"' in dumped
