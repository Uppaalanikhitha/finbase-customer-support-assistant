import re


def clean_text(text):

    text = re.sub(r"(?m)^[ \t]*Table of Contents[ \t]*$", "", text)

    text = re.sub(r"(?m)^[ \t]*•[ \t]*\[Section.*$", "", text)

    text = re.sub(r"[ \t]+", " ", text)

    text = re.sub(r"\n[ \t]*\n+", "\n\n", text)

    text = re.sub(r"\bI(?=\d)", "INR ", text)

    text = text.strip()

    return text


def extract_sections(text):
    return re.findall(
        r"(?m)^Section\s+\d+\s*:[^\n]+",
        text
    )


def preprocess_documents(records):

    cleaned_records = []
    current_sections = {}

    for record in records:

        cleaned_text = clean_text(record["text"])
        source = record["metadata"]["source"]

        if cleaned_text:

            sections = extract_sections(cleaned_text)

            if sections:
                current_sections[source] = sections[-1]
                section_text = " | ".join(sections)
            else:
                section_text = current_sections.get(source, "")

            cleaned_records.append({
                "text": cleaned_text,
                "metadata": {
                    **record["metadata"],
                    "sections": section_text
                }
            })

    return cleaned_records