"""Lab 1b: extractor schema and few-shot hygiene (no keys)."""

from google.genai import types

from dukkan.testing import ScriptedLlm, call, run_turns, text


def _tool_responses(events, name):
    out = []
    for ev in events:
        for p in (ev.content.parts if ev.content else []) or []:
            if p.function_response and p.function_response.name == name:
                out.append(p.function_response.response)
    return out


async def test_extractor_schema_and_examples_do_not_leak_test_set():
    import json
    from pathlib import Path

    from dukkan_extractor.agent import INSTRUCTION, MessageIntent

    m = MessageIntent.model_validate_json('{"intent":"order_status","language":"franco","order_id":"DK-10517","urgency":"normal"}')
    assert m.order_id == "DK-10517"
    test_file = Path(__file__).resolve().parents[1] / "data" / "lab1b_test.jsonl"
    for line in test_file.read_text(encoding="utf-8").splitlines():
        assert json.loads(line)["text"] not in INSTRUCTION


