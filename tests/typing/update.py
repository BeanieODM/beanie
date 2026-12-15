from collections.abc import Mapping
from typing import Any

from beanie.odm.operators.update.array import (
    AddToSet,
    Pop,
    Pull,
    PullAll,
    Push,
)
from beanie.odm.operators.update.bitwise import Bit
from beanie.odm.operators.update.general import (
    CurrentDate,
    Inc,
    Max,
    Min,
    Mul,
    Rename,
    Set,
    SetOnInsert,
    SetRevisionId,
    Unset,
)
from tests.typing.models import Test


async def update_general() -> None:
    doc = await Test.find_one()
    assert doc is not None
    await doc.update(Set({Test.foo: "foo"}))
    await doc.update(Inc({Test.foo: 1}))
    await doc.update(Max({Test.foo: 1}))
    await doc.update(Min({Test.foo: 1}))
    await doc.update(Mul({Test.foo: 2}))
    await doc.update(Rename({Test.foo: "foo2"}))
    await doc.update(SetOnInsert({Test.foo: "foo"}))
    await doc.update(Unset({Test.foo: ""}))
    await doc.update(CurrentDate({Test.foo: True}))


async def update_array() -> None:
    doc = await Test.find_one()
    assert doc is not None
    await doc.update(AddToSet({Test.foo: "foo"}))
    await doc.update(Pop({Test.foo: 1}))
    await doc.update(Pull({Test.foo: "foo"}))
    await doc.update(PullAll({Test.foo: ["foo"]}))
    await doc.update(Push({Test.foo: "foo"}))


async def update_bitwise() -> None:
    doc = await Test.find_one()
    assert doc is not None
    await doc.update(Bit({Test.foo: {"and": 1}}))


def set_revision_id() -> Mapping[str, Any]:
    return SetRevisionId("revision").query
