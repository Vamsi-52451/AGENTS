from langchain.tools import StructuredTool
from pydantic import BaseSchema

def write_report(filename, html):
    with open(filename, 'w') as f:
        f.write(html)

class WriteReportArgsSchema(BaseModel):
    filename: str
    html: str

write_report_tool = StructuredTool.from_function(
    name="write_report",
    description="Write an HTML file to disk. Use"
    func=write_report,
    args_schema=WriteReportArgsSchema

)            