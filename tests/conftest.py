import os
import tempfile

# base temporaire : les tests ne touchent jamais aux vrais documents
os.environ["DOCUSEARCH_DB"] = os.path.join(tempfile.mkdtemp(), "test.db")
os.environ["OLLAMA_URL"] = "http://127.0.0.1:1"  # aucun service externe pendant les tests
