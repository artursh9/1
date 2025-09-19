# JSON Schema v1.0

Це основна структура даних, яка передається між ядрами системи.

{
  "documentId": "string",
  "documentTitle": "string",
  "metadata": {
    "sourceFile": "string",
    "createdAt": "datetime_isoformat"
  },
  "content": [
    {
      "type": "section",
      "title": "string",
      "level": "int",
      "children": [
        {
          "type": "paragraph",
          "stepId": "string (e.g., 2.1.1)",
          "text": "string",
          "image": {
            "sourceFile": "string_or_null",
            "extractedData": "dict_or_null",
            "semanticDescription": "string_or_null",
            "caption": "string_or_null"
          }
        },
        {
          "type": "table",
          "tableId": "string",
          "data": "list_of_lists"
        }
      ]
    }
  ]
}