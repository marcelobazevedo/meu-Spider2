import zipfile
import os

content_types = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
</Types>"""

rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""

document_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
    <w:p><w:r><w:t>Natural Language Queries for Dairy Decision Support</w:t></w:r></w:p>
    
    <w:p><w:r><w:t xml:space="preserve">Dairy teams frequently need rapid answers from production databases to support feeding, health, and economic decisions, yet routine SQL use can limit access for many technical and management roles. This study evaluated whether natural-language querying can provide practical decision support in dairy production by comparing the two best-performing SQL-generation strategies in this benchmark: few-shot prompting and a multi-step agent workflow. The evaluation was conducted in one real production context using 30 domain-focused tasks representing common management needs, including lot-level summaries, temporal filtering, recent-value retrieval, production differences, feeding-cost indicators, udder-health indicators, and economic indicators.</w:t></w:r></w:p>

    <w:p><w:r><w:t xml:space="preserve">Both strategies were tested under the same data scope and execution protocol. In this context, SQL is the language used to query information stored in farm databases. For each task, generated SQL was executed and compared against reference outcomes. The primary outcome was execution accuracy (EX), interpreted as the proportion of tasks with correct final results. Secondary outcomes were success rate (SR), normalized Levenshtein distance, and valid efficiency score (VES). Exact string match was retained only as a structural descriptor and not as the primary usefulness criterion. This metric hierarchy was adopted because operational value in farm analytics is determined by correct and reliable answers, even when semantically equivalent SQL statements differ in structure.</w:t></w:r></w:p>

    <w:p><w:r><w:t xml:space="preserve">Descriptive results showed higher performance for the agent workflow (EX = 80.0%; SR = 100.0%) than for few-shot prompting (EX = 46.7%; SR = 100.0%). Levenshtein and VES patterns were directionally coherent with this ordering, indicating better functional behavior for the agent workflow in this task set. In practical terms, this means that more producer-oriented questions were answered correctly when the staged workflow was applied.</w:t></w:r></w:p>

    <w:p><w:r><w:t xml:space="preserve">To provide inferential evidence, the two selected strategies were compared with a paired t-test (ttest_rel) using task-level EX outputs, with statistical significance interpreted at P &lt; 0.05. The direct contrast between agent and few-shot showed a statistically significant difference (t = 2.28; P = 0.0003), supporting the observed descriptive advantage of the agent workflow. To complement the p-values and communicate expected reliability under similar operational conditions, the confidence-oriented reporting demonstrated a mean absolute difference of +33.3 percentage points in favor of the agent (95% CI: [15.4%, 51.2%]).</w:t></w:r></w:p>

    <w:p><w:r><w:t xml:space="preserve">These results indicate that natural-language interfaces can be operationally useful for dairy decision support when evaluated by execution-level correctness. The findings are domain-scoped and should be interpreted as evidence within this production setting, not as broad cross-domain generalization. For animal production audiences, the main practical implication is reduced time-to-answer for routine herd and feeding questions without requiring direct SQL authoring by end users. Future work should include multi-farm validation, seasonal robustness analysis, and user-centered field studies to quantify adoption impact, trust, and decision consistency, thereby strengthening external validity for applied dairy management.</w:t></w:r></w:p>

    <w:p><w:r><w:t xml:space="preserve">Keywords: dairy systems, decision support, natural language interface, database querying, execution accuracy</w:t></w:r></w:p>
  </w:body>
</w:document>"""

with zipfile.ZipFile('/home/marcelo/Development/meu-Spider2/2025/texto2.docx', 'w') as docx:
    docx.writestr('[Content_Types].xml', content_types)
    docx.writestr('_rels/.rels', rels)
    docx.writestr('word/document.xml', document_xml)

print("Generated texto2.docx")
