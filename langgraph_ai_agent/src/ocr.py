from pdf2image import convert_from_path
import tempfile
import os
from openai import OpenAI
import base64
import json
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = """
You are an advanced document OCR and structure extraction engine.

Extract ALL information from the document including:

1. All visible text
2. Tables (preserve headers and row structure)
3. Checkboxes (true if checked, false if unchecked, "uncertain" if unclear)
4. Key-value pairs
5. JSON blocks (preserve structure exactly)
6. Signatures (detect presence)
7. Images (describe briefly)
8. Page number

Return STRICT JSON following this structure:

{
  "pages": [
    {
      "page_number": number,
      "text_blocks": [
        {
          "text": string
        }
      ],
      "tables": [
        {
          "headers": [string],
          "rows": [[string]]
        }
      ],
      "checkboxes": [
        {
          "label": string,
          "checked": boolean
        }
      ],
      "key_value_pairs": [
        {
          "key": string,
          "value": string
        }
      ],
      "detected_json_blocks": [object],
      "images": [
        {
          "description": string
        }
      ],
      "signatures_detected": boolean
    }
  ]
}
"""

client = OpenAI()

def encode_image(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def ocr_image(image_path):
    base64_image = encode_image(image_path)

    response = client.responses.create(
        model="gpt-4.1",
        input=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": [
                    {"type": "input_text", "text": "Extract full structured OCR as JSON."},
                    {
                        "type": "input_image",
                        "image_url": f"data:image/png;base64,{base64_image}"
                    }
                ]
            }
        ]
    )

    # v2 SDK returns text here
    raw_output = response.output_text

    return json.loads(raw_output)

def ocr_pdf(pdf_path):
    pages = convert_from_path(pdf_path, dpi=300)
    all_results = {"pages": []}

    for i, page in enumerate(pages):
        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
            page.save(tmp.name, "PNG")

            page_result = ocr_image(tmp.name)
            page_result["pages"][0]["page_number"] = i + 1
            all_results["pages"].append(page_result["pages"][0])

            os.unlink(tmp.name)

    return all_results


pdf_result = ocr_pdf("Resume.pdf")
print(json.dumps(pdf_result, indent=2))