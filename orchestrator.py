import uuid, time
from agents.planner import PlannerAgent
from agents.worker import WorkerAgent
from agents.evaluator import EvaluatorAgent
from memory.memory import MemoryBank
from utils.logger_setup import logger
class Orchestrator:
    def __init__(self):
        self.planner = PlannerAgent(); self.evaluator = EvaluatorAgent(); self.memory = MemoryBank(); self.results_store = {}
    def run(self, session_id: str, problem: str):
        logger.info(f'Orchestrator: session {session_id} start')
        session_data = self.memory.load_session(session_id) or {}
        plan = self.planner.plan(problem)
        logger.info(f'Plan: {plan.get("plan_id")}')
        tasks = [
            {'type':'search', 'query': f'{problem} enterprise impact'},
            {'type':'search', 'query': f'{problem} best practices'},
            {'type':'summarize', 'text': plan['plan_text'][:800]}
        ]
        worker_threads = []
        for idx,t in enumerate(tasks):
            task_id = f'task-{idx}-{uuid.uuid4().hex[:6]}'
            w = WorkerAgent(task_id, t, self.results_store); worker_threads.append(w); w.start()
        start = time.time(); timeout = 25
        for w in worker_threads:
            elapsed = time.time() - start; remaining = max(0, timeout - elapsed); w.join(remaining)
        session_data['last_plan'] = plan; session_data['last_results'] = self.results_store
        self.memory.save_session(session_id, session_data)
        evals = {}
        for tid,res in self.results_store.items():
            if 'results' in res:
                evals[tid] = self.evaluator.evaluate_search_quality(res['results'])
            elif 'rc' in res:
                evals[tid] = self.evaluator.evaluate_code_result(res)
            else:
                evals[tid] = {'note':'unknown_result_type'}
        session_data['last_evals'] = evals; self.memory.save_session(session_id, session_data)
        logger.info('Orchestrator: run complete')
        return {'session_id': session_id, 'plan': plan, 'results': self.results_store, 'evaluations': evals}
