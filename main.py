import uuid, argparse
from orchestrator import Orchestrator
from utils.logger_setup import logger
from flask import Flask, request, jsonify
app = Flask(__name__); orch = Orchestrator()
@app.route('/api/run', methods=['POST'])
def run_api():
    content = request.json or {}; problem = content.get('problem','')
    if not problem: return jsonify({'error':'problem required'}),400
    session_id = content.get('session_id') or str(uuid.uuid4())
    res = orch.run(session_id, problem); return jsonify(res)
def cli_main():
    parser = argparse.ArgumentParser(); parser.add_argument('--problem','-p',type=str,help='Problem description'); parser.add_argument('--serve',action='store_true',help='Run server')
    args = parser.parse_args()
    if args.serve:
        logger.info('Starting Flask server on http://127.0.0.1:5000'); app.run(debug=False,port=5000)
    elif args.problem:
        session_id = str(uuid.uuid4()); res = orch.run(session_id, args.problem); print(res)
    else:
        parser.print_help()
if __name__ == '__main__': cli_main()
