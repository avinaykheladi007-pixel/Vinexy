# VINEXY GPU backend

Development scaffold only. No inference model installed. On a GPU machine with compatible CUDA PyTorch, install requirements and run `uvicorn app:app --host 127.0.0.1 --port 8000` from this directory. Visit http://127.0.0.1:8000/health to check GPU availability. Do not expose this development server publicly. Production requires authentication, HTTPS, upload limits, duration validation and inference integration. GitHub Pages cannot run Python. Free GPU quotas are not guaranteed.
