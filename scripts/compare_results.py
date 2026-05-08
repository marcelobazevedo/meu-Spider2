import json
from pathlib import Path
import pandas as pd
from typing import Dict, Any
import argparse


def _pct(summary: Dict[str, Any], raw_key: str, pct_key: str) -> float:
    if pct_key in summary:
        try:
            return float(summary[pct_key])
        except Exception:
            return 0.0
    try:
        return float(summary.get(raw_key, 0.0)) * 100.0
    except Exception:
        return 0.0

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--predictions", default="predictions", help="Diretório raiz com subpastas zero-shot/few-shot/agent.")
    parser.add_argument("--output", default="results_comparison.md", help="Arquivo markdown de saída.")
    args = parser.parse_args()

    root = Path(__file__).parent.parent
    predictions_dir = (root / args.predictions).resolve() if not Path(args.predictions).is_absolute() else Path(args.predictions)
    modes = ["zero-shot", "few-shot", "agent"]
    
    all_summaries = []
    
    for mode in modes:
        report_path = predictions_dir / mode / "evaluation_report.json"
        if report_path.exists():
            with open(report_path, "r") as f:
                data = json.load(f)
                summary = data.get("summary", {})
                all_summaries.append({
                    "Modo": mode,
                    "Tasks": int(summary.get("total_tasks", 0) or 0),
                    "SR %": round(_pct(summary, "success_rate", "success_rate_pct"), 2),
                    "EM %": round(_pct(summary, "exact_match_accuracy", "exact_match_accuracy_pct"), 2),
                    "EX %": round(_pct(summary, "execution_accuracy", "execution_accuracy_pct"), 2),
                    "EX value %": round(_pct(summary, "execution_accuracy_value_only", "execution_accuracy_value_only_pct"), 2),
                    "Levenshtein %": round(_pct(summary, "avg_levenshtein", "avg_levenshtein_pct"), 2),
                    "VES %": round(_pct(summary, "valid_efficiency_score", "valid_efficiency_score_pct"), 2),
                })
    
    if not all_summaries:
        print("Nenhum relatório encontrado. Execute o benchmark primeiro.")
        return

    df = pd.DataFrame(all_summaries)
    cols = ["Modo", "Tasks", "SR %", "EM %", "EX %", "EX value %", "Levenshtein %", "VES %"]
    df = df[cols]
    
    print("\n" + "="*80)
    print("COMPARATIVO FINAL DE ABORDAGENS")
    print("="*80)
    print(df.to_string(index=False, formatters={
        "SR %": lambda x: f"{x:.2f}",
        "EM %": lambda x: f"{x:.2f}",
        "EX %": lambda x: f"{x:.2f}",
        "EX value %": lambda x: f"{x:.2f}",
        "Levenshtein %": lambda x: f"{x:.2f}",
        "VES %": lambda x: f"{x:.2f}",
    }))
    print("="*80)
    
    # Salvar comparativo em Markdown para o usuário
    md_output = (root / args.output).resolve() if not Path(args.output).is_absolute() else Path(args.output)
    with open(md_output, "w", encoding="utf-8") as f:
        f.write("# Comparativo de Performance: Spider-Graph\n\n")
        try:
            f.write(df.to_markdown(index=False))
        except Exception:
            f.write(df.to_string(index=False))
        f.write("\n\n*Legenda: EM (Exact Match), Exec (Execution Accuracy), VES (Valid Efficiency Score)*\n")
        
    print(f"\nComparativo salvo em: {md_output}")

if __name__ == "__main__":
    main()
