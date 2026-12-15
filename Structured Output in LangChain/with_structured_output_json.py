from langchain_ollama import ChatOllama
from dotenv import load_dotenv
from typing import TypedDict, Annotated, Optional, Literal
from pydantic import BaseModel, Field

load_dotenv()
model = ChatOllama(
    model="qwen2.5:1.5b",
    base_url="http://127.0.0.1:11434",
    temperature=0.7
)

# JSON Schema
json_schema = {
  "title": "Review",
  "type": "object",
  "properties": {
    "key_themes": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "Write down all the key themes discussed in the review in a list"
    },
    "summary": {
      "type": "string",
      "description": "A brief summary of the review"
    },
    "sentiment": {
      "type": "string",
      "enum": ["pos", "neg"],
      "description": "Return sentiment of the review either negative, positive or neutral"
    },
    "pros": {
      "type": ["array", "null"],
      "items": {
        "type": "string"
      },
      "description": "Write down all the pros inside a list"
    },
    "cons": {
      "type": ["array", "null"],
      "items": {
        "type": "string"
      },
      "description": "Write down all the cons inside a list"
    },
    "name": {
      "type": ["string", "null"],
      "description": "Write the name of the reviewer"
    }
  },
  "required": ["key_themes", "summary", "sentiment"]
}


structured_model = model.with_structured_output(json_schema)
result = structured_model.invoke("""After three weeks with the TechNova Apex 15 Pro Max, it clearly ranks among top-tier flagships, 
pairing a durable titanium build and an ultra-bright 6.8-inch LTPO AMOLED display with blazing-fast performance. 
Its 1-inch primary camera sensor delivers remarkable dynamic range and low-light detail, 
while the 5,500mAh battery easily stretches into a second day of use. 
However, sustained gaming causes noticeable warmth, the software includes pre-installed bloatware, and 45W wired charging lags behind modern rivals.

Pros

• Stunning Display: Ultra-bright, color-accurate 120Hz LTPO panel with virtually non-existent bezels.
• Versatile Camera System: Exceptional low-light performance and natural bokeh from the 1-inch main sensor.
• Two-Day Battery Life: Massive 5,500mAh silicon-carbon battery easily handles heavy daily usage.
• Premium Build Quality: Durable titanium chassis with IP68 dust and water resistance.

Cons

• Sluggish Charging Speeds: Capped at 45W wired charging, taking over an hour for a full top-up.
• Thermal Throttling: Gets noticeably warm during extended gaming or prolonged 4K60 video shoots.
• Pre-Installed Bloatware: Ships with several unnecessary third-party apps out of the box.
• Ergonomic Bulk: The flat edges and heavy frame make one-handed operation uncomfortable over time.

Review By Nitish Singh
""")

print(result)
