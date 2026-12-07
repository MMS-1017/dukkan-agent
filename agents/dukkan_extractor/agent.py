"""Lab 1b: turn messy customer messages into clean, validated JSON.

The agent reads one message in any of four language styles and fills the
MessageIntent schema. run_extraction.py scores it on 12 labelled test messages.

Your tasks (see the Lab 1b guide):
1. Write INSTRUCTION: what the agent does, one line per label, "return only JSON".
2. Add three few-shot examples: one Franco-Arabic, one Egyptian dialect, one with
   no order ID. Do NOT copy messages from data/lab1b_test.jsonl.
3. Run: python run_extraction.py   Improve, and record each change in docs/lab1b_notes.md.
"""
from typing import Literal

from google.adk import Agent
from google.genai import types
from pydantic import BaseModel, Field

from dukkan.config import get_model

Intent = Literal["order_status", "return_request", "delivery_delay", "complaint", "other"]
Lang = Literal["english", "arabic", "egyptian", "franco", "mixed"]


class MessageIntent(BaseModel):
    intent: Intent = Field(description="What the customer wants.")
    language: Lang = Field(description="The language style the customer wrote in.")
    order_id: str | None = Field(description="Order ID in the form DK-12345, or null if none is given.")
    urgency: Literal["low", "normal", "high"] = Field(description="How urgent the request is.")


# TODO: write the instruction. Define every label in one line.
INSTRUCTION = """ou classify customer messages for Dukkan, an Egyptian online store.
# Read one message and return ONLY a JSON object that matches the schema. No other text.

- intent:
  - order_status: asks about an order's current location or status without mentioning a delay
  - delivery_delay: reports that an order is late, delayed, or has not arrived as expected
  - return_request: requests a return, exchange, or refund, including cases involving damaged items
  - complaint: expresses dissatisfaction with staff, couriers, billing, or overall service, excluding delivery delays alone
  - other: covers all other requests, such as shipping fees, warranties, payment methods, or expressions of thanks

- language:
  - english: message written entirely in English
  - arabic: Modern Standard Arabic (MSA), written in Arabic script
  - egyptian: Egyptian Arabic dialect, written in Arabic script (e.g., عايز، فين، بتاعي، اتأخر)
  - franco: Arabic written using Latin characters and numbers (e.g., 3ayez, 7aga, et2a5ar)
  - mixed: message that combines English with Arabic script or Franco-Arabic

- order_id:
  - Extract the order ID and normalize it to the format DK- followed by the original characters
  - Examples: "dk10482" or "DK 10482" → "DK-10482"
  - Preserve non-digit characters exactly as provided (e.g., the letter O must not be converted to zero)
  - Return null if no order ID is present

- urgency:
  - high: customer expresses frustration, reports a delayed or damaged order, mentions an incorrect charge, or requests immediate action
  - normal: routine inquiries about a specific order or product
  - low: general questions or expressions of thanks


# Examples:
# Message: 3ayez arga3 el mobile, el size msh mazboot
# {"intent": "return_request", "language": "franco", "order_id": null, "urgency": "normal"}

# Message: طلبت مقاس غلط في DK-10490 وعايز أبدله
# {"intent": "return_request", "language": "egyptian", "order_id": "DK-10490", "urgency": "normal"}

# Message: Do you deliver to Luxor?
# {"intent": "other", "language": "english", "order_id": null, "urgency": "low"}
"""

# INSTRUCTION = """You classify customer messages for Dukkan, an Egyptian online store.
# Read one message and return ONLY a JSON object that matches the schema. No other text.

root_agent = Agent(
    name="dukkan_extractor",
    model=get_model(),
    description="Extracts intent, language, order ID and urgency from a customer message.",
    instruction=INSTRUCTION,
    output_schema=MessageIntent,
    generate_content_config=types.GenerateContentConfig(temperature=0.0),
)
