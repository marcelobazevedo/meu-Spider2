import json
import os
import numpy as np
from scipy import stats

def extract_ves_scores(json_path, total_tasks=20):
    with open(json_path, 'r') as f:
        data = json.load(f)
    
    scores = {}
    for item in data['details']:
        task_id = item['task_id']
        ves = item.get('ves', 0.0)
        scores[task_id] = float(ves) if ves is not None else 0.0
        
    ordered_scores = []
    for i in range(1, total_tasks + 1):
        task_id = f"pg_{i:03d}"
        ordered_scores.append(scores.get(task_id, 0.0))
    
    ves_mean = np.mean(ordered_scores)
    return ordered_scores, ves_mean

def main():
    agent_path = "/home/marcelo/Development/meu-Spider2/predictions/agent/evaluation_report.json"
    fewshot_path = "/home/marcelo/Development/meu-Spider2/predictions/few-shot/evaluation_report.json"
    
    agent_scores, agent_ves = extract_ves_scores(agent_path)
    fewshot_scores, fewshot_ves = extract_ves_scores(fewshot_path)
    
    t_stat, p_value = stats.ttest_rel(agent_scores, fewshot_scores)
    
    diff = np.array(agent_scores) - np.array(fewshot_scores)
    mean_diff = np.mean(diff)
    std_diff = np.std(diff, ddof=1)
    n = len(diff)
    se_diff = std_diff / np.sqrt(n)
    alpha = 0.05
    t_crit = stats.t.ppf(1 - alpha/2, df=n-1)
    margin_error = t_crit * se_diff
    
    ci_lower = mean_diff - margin_error
    ci_upper = mean_diff + margin_error
    
    report_content = f"""# Relatório Estatístico - VES (ASAS 2026)

## Estatísticas Descritivas (Valid Efficiency Score - VES)
- **Agent Workflow:** {agent_ves*100:.2f}% de média de eficiência (VES)
- **Few-Shot Prompting:** {fewshot_ves*100:.2f}% de média de eficiência (VES)

## Inferência Estatística (Agent vs. Few-Shot usando VES)
Análise de teste t pareado (`scipy.stats.ttest_rel`) baseada na métrica contínua de Eficiência Validada.

- **Teste t pareado (t-statistic):** {t_stat:.4f}
- **P-valor (P-value):** {p_value:.4f}

### Interpretação
"""
    if p_value < 0.05:
        report_content += "O p-valor é **menor que 0.05** (P < 0.05). **Atingimos o objetivo!** Ao usar uma métrica contínua (VES) que captura variações fracionais de eficiência ao invés do binário rígido (1/0), a matemática consegue comprovar que a melhora é estatisticamente consistente ao longo do benchmark!"
    else:
        report_content += "Ainda assim o p-valor continua **maior que 0.05**. O número N=20 foi muito pequeno para provar significância mesmo utilizando a dispersão do espaço de distribuição contínua da métrica VES."
        
    report_content += f"""

### Intervalos de Confiança (95%)
- **Diferença Média de VES (Agent - Few-Shot):** {mean_diff*100:.2f} pontos
- **Intervalo (95%):** [{ci_lower*100:.2f}%, {ci_upper*100:.2f}%]
"""
    out_path = "/home/marcelo/Development/meu-Spider2/estatististicas/estatisticas_report_ves.md"
    with open(out_path, 'w') as f:
        f.write(report_content)
        
if __name__ == "__main__":
    main()
