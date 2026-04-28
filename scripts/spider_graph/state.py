from typing import Annotated, TypedDict, List, Dict, Any, Optional
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages

class SpiderState(TypedDict):
    """
    Representa o estado interno do agente Spider-Graph.
    
    Atributos:
        messages: Histórico de mensagens da conversa (auditável e persistente).
        task_id: ID da tarefa atual.
        question: Pergunta original do usuário.
        tables: Lista de tabelas candidatas sugeridas pela tarefa.
        output_artifact: Nome do arquivo de saída esperado.
        schema_context: DDL e metadados das tabelas descobertos durante a execução.
        sampled_data: Exemplos de dados reais (rows) para análise semântica.
        few_shot_context: Exemplos few-shot relevantes para a pergunta atual.
        schema_linking_plan: Plano estruturado de tabelas/colunas/joins para guiar SQL generation.
        persistent_learnings: Lista de fatos novos que devem ser salvos no fim da execução.
        current_step: Contador de iterações do agente.
        max_steps: Limite de passos definido no config.
        final_sql: O SQL final gerado para submissão.
        finished: Flag que indica que o generator encontrou uma SQL candidata.
        validated: True se a SQL candidata passou na validação de resultados.
        retry_count: Número de tentativas de re-exploração já realizadas.
        retry_hint: Mensagem de erro para guiar a próxima re-exploração.
        fatal_error: Erro terminal da tarefa (ex.: indisponibilidade de modelo).
        model_timeout_seconds: Timeout efetivo por chamada ao modelo.
        candidate_sqls: Lista de candidatos SQL gerados para validação guiada por execução.
        candidate_errors: Erros de execução observados ao validar candidatos.
        plan_text: Plano estruturado gerado a partir da pergunta em linguagem natural.
        last_db_error: Último erro de execução SQL retornado pelo PostgreSQL.
        stage_metrics: Métricas por etapa do pipeline (planner/sql_generator/executor_repair).
    """
    messages: Annotated[List[BaseMessage], add_messages]
    task_id: str
    question: str
    tables: List[str]
    output_artifact: str
    schema_context: str
    sampled_data: str
    few_shot_context: str
    schema_linking_plan: str
    persistent_learnings: List[Dict[str, str]]
    current_step: int
    max_steps: int
    final_sql: Optional[str]
    finished: bool
    validated: bool
    retry_count: int
    retry_hint: str
    fatal_error: Optional[str]
    model_timeout_seconds: float
    candidate_sqls: List[str]
    candidate_errors: List[str]
    plan_text: str
    last_db_error: Optional[str]
    stage_metrics: Dict[str, float]
