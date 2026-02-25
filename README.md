# OpenAILearning

A personal playground repo for learning and experimenting with **OpenAI APIs** in **Python**.  
I’ll keep pushing small demos, utilities, and experiments as I learn.

## What’s inside?

- Python examples using OpenAI APIs
- Quick experiments (small scripts, prototypes)
- Notes-by-code as I learn

## Prerequisites

- Python 3.10+ (recommended)
- An OpenAI API key

## Setup

1. **Clone the repo**
   ```bash
   git clone https://github.com/iAbhinavKarn/OpenAILearning.git
   cd OpenAILearning
   ```

2. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv .venv
   # macOS/Linux
   source .venv/bin/activate
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**
   - If there is a `requirements.txt`:
     ```bash
     pip install -r requirements.txt
     ```
   - Or install as needed for the script you’re running.

## Environment Variables (.env)

Most scripts will expect an API key via a `.env` file.

1. Create a file named **`.env`** in the project root.
2. Add your OpenAI key using the variable name you use in code.

Example:
```env
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxx
```

Notes:
- The key name is intentionally kept as `sk` (as requested).
- Never commit your `.env` file.

## Running

Run a script with:
```bash
python path/to/script.py
```

If the script uses `.env`, make sure it loads it (commonly via `python-dotenv`).

## OCR Demo Response (sample)

If you’re testing OCR parsing/output, use this as a **demo response**:

```json
{
  "pages": [
    {
      "page_number": 1,
      "text_blocks": [
        { "text": "YN" },
        { "text": "ABHINAV KARN\nPROFESSION OR INDUSTRY | LINK TO OTHER ONLINE PROPERTIES:\nPORTFOLIO/WEBSITE/BLOG" },
        { "text": "OBJECTIVE\nTo get started, click placeholder text and start typing. Be brief: one or two sentences." },
        { "text": "SKILLS\nExplain what you\u2019re especially good at. What sets you apart? Use your own language\u2014not jargon." },
        { "text": "EXPERIENCE\nJOB TITLE \u2022 COMPANY \u2022 DATES FROM \u2013 TO\nSummarize your key responsibilities, leadership, and most stellar accomplishments. Don\u2019t list everything; keep it relevant and include data that shows the impact you made.\n\nJOB TITLE \u2022 COMPANY \u2022 DATES FROM \u2013 TO\nThink about the size of the team you led, the number of projects you balanced, or the number of articles you wrote." },
        { "text": "EDUCATION\nDEGREE \u2022 DATE EARNED \u2022 SCHOOL\nYou might want to include your GPA and a summary of relevant coursework, awards, and honors.\n\nDEGREE \u2022 DATE EARNED \u2022 SCHOOL\nOn the Home tab of the ribbon, check out Styles to apply the formatting you need with just a click." },
        { "text": "VOLUNTEER EXPERIENCE OR LEADERSHIP\nDid you manage a team for your club, lead a project for your favorite charity, or edit your school newspaper? Go ahead and describe experiences that illustrate your leadership abilities." },
        { "text": "EMAIL" },
        { "text": "TWITTER HANDLE" },
        { "text": "TELEPHONE" },
        { "text": "LINKEDIN URL" }
      ],
      "tables": [],
      "checkboxes": [],
      "key_value_pairs": [],
      "detected_json_blocks": [],
      "images": [
        { "description": "Red and white circular logo with the letters 'YN' in the center." },
        { "description": "Red envelope icon, representing email." },
        { "description": "Red Twitter bird icon, representing a Twitter handle." },
        { "description": "Red telephone icon, representing a telephone number." },
        { "description": "Red LinkedIn icon, representing a LinkedIn URL." }
      ],
      "signatures_detected": false
    }
  ]
}
```

## Safety / Secrets

- Do **not** commit `.env`
- Rotate your API key immediately if it’s ever exposed

## License

No license added yet. If you want, add an MIT License later.
