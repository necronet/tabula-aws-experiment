import tabula

def handler(event, context):
    pdf_path = event.get("pdf_path", "/tmp/sample.pdf")

    try:
        dfs = tabula.read_pdf(pdf_path, pages="all")

        return {
            "status": "success",
            "tables_found": len(dfs),
            "tables_preview": [df.head(3).to_dict() for df in dfs]  # show first 3 rows
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

