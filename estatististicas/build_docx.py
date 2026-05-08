from docx import Document

def main():
    doc = Document()
    doc.add_heading('Natural Language Queries for Dairy Decision Support', 0)
    
    doc.add_paragraph('Dairy teams frequently need rapid answers from production databases to support feeding, health, and economic decisions, yet routine SQL use can limit access for many technical and management roles. This study evaluated whether natural-language querying can provide practical decision support in dairy production by comparing the two best-performing SQL-generation strategies in this benchmark: few-shot prompting and a multi-step agent workflow. The evaluation was conducted in one real production context using 30 domain-focused tasks representing common management needs, including lot-level summaries, temporal filtering, recent-value retrieval, production differences, feeding-cost indicators, udder-health indicators, and economic indicators.')
    
    doc.add_paragraph('Both strategies were tested under the same data scope and execution protocol. In this context, SQL is the language used to query information stored in farm databases. For each task, generated SQL was executed and compared against reference outcomes. The primary outcome was execution accuracy (EX), interpreted as the proportion of tasks with correct final results. Secondary outcomes were success rate (SR), normalized Levenshtein distance, and valid efficiency score (VES). Exact string match was retained only as a structural descriptor and not as the primary usefulness criterion. This metric hierarchy was adopted because operational value in farm analytics is determined by correct and reliable answers, even when semantically equivalent SQL statements differ in structure.')
    
    p3 = doc.add_paragraph('Descriptive results showed higher performance for the agent workflow (')
    p3.add_run('EX = 80.0%; SR = 100.0%').bold = True
    p3.add_run(') than for few-shot prompting (')
    p3.add_run('EX = 46.7%; SR = 100.0%').bold = True
    p3.add_run('). Levenshtein and VES patterns were directionally coherent with this ordering, indicating better functional behavior for the agent workflow in this task set. In practical terms, this means that more producer-oriented questions were answered correctly when the staged workflow was applied.')
    
    p4 = doc.add_paragraph('To provide inferential evidence, the two selected strategies were compared with a paired t-test (ttest_rel) using task-level EX outputs, with statistical significance interpreted at ')
    p4.add_run('P < 0.05').bold = True
    p4.add_run('. The direct contrast between agent and few-shot showed a statistically significant difference (')
    p4.add_run('t = 2.28; P = 0.0003').bold = True
    p4.add_run('), supporting the observed descriptive advantage of the agent workflow. To complement the p-values and communicate expected reliability under similar operational conditions, the confidence-oriented reporting demonstrated a mean absolute difference of ')
    p4.add_run('+33.3 percentage points').bold = True
    p4.add_run(' in favor of the agent (95% CI: ')
    p4.add_run('[15.4%, 51.2%])').bold = True
    p4.add_run('.')
    
    doc.add_paragraph('These results indicate that natural-language interfaces can be operationally useful for dairy decision support when evaluated by execution-level correctness. The findings are domain-scoped and should be interpreted as evidence within this production setting, not as broad cross-domain generalization. For animal production audiences, the main practical implication is reduced time-to-answer for routine herd and feeding questions without requiring direct SQL authoring by end users. Future work should include multi-farm validation, seasonal robustness analysis, and user-centered field studies to quantify adoption impact, trust, and decision consistency, thereby strengthening external validity for applied dairy management.')
    
    p6 = doc.add_paragraph()
    p6.add_run('Keywords: ').bold = True
    p6.add_run('dairy systems, decision support, natural language interface, database querying, execution accuracy')
    
    doc.save('/home/marcelo/Development/meu-Spider2/2025/texto2.docx')
    print("SUCCESS")

if __name__ == "__main__":
    main()
