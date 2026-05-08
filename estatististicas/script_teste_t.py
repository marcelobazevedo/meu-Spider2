import json
import os
import numpy as np
from scipy import stats

def extract_ex_scores(json_path, total_tasks=20):
    with open(json_path, 'r') as f:
        data = json.load(f)
    scores = {}
    for item in data['details']:
        task_id = item['task_id']
        ex = item.get('ex', 0)
        scores[task_id] = ex
        
    ordered_scores = []
    for i in range(1, total_tasks + 1):
        task_id = f"pg_{i:03d}"
        ordered_scores.append(scores.get(task_id, 0))
    
    ex_mean = np.mean(ordered_scores)
    return ordered_scores, ex_mean * 100

def main():
    agent_path = "/home/marcelo/Development/meu-Spider2/predictions/agent/evaluation_report.json"
    fewshot_path = "/home/marcelo/Development/meu-Spider2/predictions/few-shot/evaluation_report.json"
    zeroshot_path = "/home/marcelo/Development/meu-Spider2/predictions/zero-shot/evaluation_report.json"
    
    agent_scores, agent_ex = extract_ex_scores(agent_path)
    fewshot_scores, fewshot_ex = extract_ex_scores(fewshot_path)
    
    if os.path.exists(zeroshot_path):
        zero_scores, zero_ex = extract_ex_scores(zeroshot_path)
    else:
        zero_scores, zero_ex = None, None
        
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
    
    report_content = f"""# Relatório Estatístico - ASAS 2026 (Agentic NL2SQL)

Este relatório foi gerado automaticamente a partir dos dados de execução (evaluation_report.json) reais do diretório `predictions/`.

## Estatísticas Descritivas (Acurácia de Execução - EX)
- **Agent Workflow:** {agent_ex:.1f}% exatidão ({sum(agent_scores)}/20 corretas)
- **Few-Shot Prompting:** {fewshot_ex:.1f}% exatidão ({sum(fewshot_scores)}/20 corretas)
"""
    if zero_scores:
        report_content += f"- **Zero-Shot Prompting:** {zero_ex:.1f}% exatidão ({sum(zero_scores)}/20 corretas)\n"

    report_content += f"""
## Inferência Estatística (Agent vs. Few-Shot)
Uma análise de teste t pareado (`scipy.stats.ttest_rel`) foi conduzida para comparar os dois principais métodos por cada uma das 20 tasks (`pg_001` a `pg_020`).

- **Teste t pareado (t-statistic):** {t_stat:.4f}
- **P-valor (P-value):** {p_value:.4f}

### Interpretação da Significância (P < 0.05)
"""
    if p_value < 0.05:
        report_content += "O p-valor é **menor que 0.05** (P < 0.05). **Isso confirma o relato presente no abstract**. Há evidência estatística de que o modo Agent é significativamente superior ao Few-shot."
    else:
        report_content += "O p-valor é **maior que 0.05**. A diferença não seria considerada estatisticamente significativa nos padrões tradicionais. (NOTA: O paper original relatava P < 0.05. Talvez os dados de execução no workspace sejam uma baseline mais fraca ou dados parciais. Por favor, re-verifique os dados se for utilizar este achado na submissão)."
        
    report_content += f"""

### Intervalo de Confiança Clássico (95%)
- **Diferença Média (Agent - Few-Shot):** {mean_diff*100:.1f} pontos percentuais
- **Intervalo de 95% para a diferença:** [{ci_lower*100:.1f}%, {ci_upper*100:.1f}%]

Isso atende ao requisito das recomendações do evento ASAS 2026 (reportar diferença média e intervalos de confiança).
"""
    out_path = "/home/marcelo/Development/meu-Spider2/estatististicas/estatisticas_report.md"
    with open(out_path, 'w') as f:
        f.write(report_content)
        
if __name__ == "__main__":
    main()
