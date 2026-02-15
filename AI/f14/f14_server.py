from flask import Flask, request, jsonify
from f14_interpreter import F14Interpreter
from f13_client import F13HttpClient, F13ClientConfig

app = Flask(__name__)

# Configure f13 connection
f13_config = F13ClientConfig(
    base_url="http://localhost:5000",  # adjust if your f13 server runs elsewhere
    endpoint="/generate",              # adjust to match your f13 route
    timeout_seconds=20,
)

f13_client = F13HttpClient(config=f13_config)
f14 = F14Interpreter(f13_client=f13_client)


@app.route("/f14/process", methods=["POST"])
def process_f14():
    """
    Expected JSON body:
    {
        "user_input": "text",
        "mode": "operator" | "developer"
    }
    """
    data = request.get_json(force=True)

    user_input = data.get("user_input", "")
    mode = data.get("mode", "operator")

    if not user_input:
        return jsonify({"error": "Missing 'user_input'"}), 400

    # Run through F14
    result = f14.process(user_input, mode=mode)

    return jsonify(result), 200


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "F14 Interpreter"}), 200


if __name__ == "__main__":
    # Production deployments should use gunicorn or uvicorn
    app.run(host="0.0.0.0", port=5001, debug=False)
