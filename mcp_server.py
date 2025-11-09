import json
import subprocess
from flask import Flask, request, jsonify
from transformers import pipeline

app = Flask(__name__)
classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

@app.route("/", methods=["GET"])
def health():
    return "✅ MCP Server is running. Use POST /mcp for commands."

@app.route("/mcp", methods=["POST"])
def mcp_handler():
    data = request.get_json(force=True)
    # Plain English handling
    if "query" in data:
        text = data["query"]
        labels = ["run_tests", "run_test", "list_tests", "create_test"]
        pred = classifier(text, candidate_labels=labels)
        intent = pred["labels"][0]
        print(f"Intent: {intent} from '{text}'")
        if intent == "run_tests":
            data = {"action": "run_tests", "args": {}}
        elif intent == "run_test":
            data = {"action": "run_test", "args": {"test": "tests/test_amazon_search.py"}}
        elif intent == "list_tests":
            data = {"action": "list_tests"}
        elif intent == "create_test":
            data = {"action": "create_test", "args": {"name": "test_ai_generated"}}

    action = data.get("action")
    args = data.get("args", {})

    if action == "run_test":
        test_file = args.get("test", "tests/test_amazon_search.py")
        result = subprocess.run(
            ["pytest", test_file, "-q", "--tb=short", "--json-report", "--json-report-file=report.json"],
            capture_output=True, text=True
        )
        with open("report.json", "r") as f:
            report_data = json.load(f)
        return jsonify({
            "status": "completed",
            "summary": report_data.get("summary", {}),
            "output": result.stdout
        })

    elif action == "run_tests":
        marker = args.get("marker")
        cmd = ["pytest", "-q", "--tb=short", "--json-report", "--json-report-file=report.json"]
        if marker:
            cmd += ["-m", marker]
        result = subprocess.run(cmd, capture_output=True, text=True)
        with open("report.json", "r") as f:
            report_data = json.load(f)
        return jsonify({
            "status": "completed",
            "marker": marker,
            "summary": report_data.get("summary", {}),
            "output": result.stdout
        })

    elif action == "list_tests":
        return jsonify({"tests": ["tests/test_amazon_search.py"]})

    elif action == "create_test":
        test_name = args.get("name", "test_generated")
        steps = args.get("steps", [])
        test_file = f"tests/{test_name}.py"
        with open(test_file, "w") as f:
            f.write("import pytest\nfrom pages.amazon_home_page import AmazonHomePage\n\n")
            f.write(f"@pytest.mark.generated\ndef {test_name}(page):\n")
            f.write("    home = AmazonHomePage(page)\n    home.load()\n")
            for step in steps:
                if step.get("action") == "search":
                    f.write(f"    home.search_for_item('{step['value']}')\n")
            f.write("    assert True\n")
        return jsonify({"status": "test_created", "file": test_file})

    else:
        return jsonify({"error": f"Unknown action: {action}"}), 400

if __name__ == "__main__":
    print("🚀 MCP Server running at http://localhost:5000/mcp")
    app.run(port=5000)
